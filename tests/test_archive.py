"""기존 보관함에 손대지 않고 임시 폴더에서 빌드와 로컬 서버를 검사한다."""
import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
from unittest.mock import patch

import build
import serve


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.docs = self.root / "docs"
        self.docs.mkdir()
        paths = patch.multiple(build, ROOT=self.root, DOCS=self.docs)
        paths.start()
        self.addCleanup(paths.stop)
        self.data = self.root / "data.js"
        self.index = self.root / "INDEX.md"
        self.trash = self.root / "_trash"
        self.add_doc("one")
        build.rebuild()

    def add_doc(self, slug, extra=""):
        folder = self.docs / "img" / slug
        folder.mkdir(parents=True)
        (folder / "cover.png").write_bytes(b"cover")
        (self.docs / f"{slug}.md").write_text(
            f"---\ntitle: [{slug}]\ncategory: 도구\nsummary: 요약\ndate: 2026-12-01\n"
            f"released: 2026-06\ncover: img/{slug}/cover.png\n{extra}---\n본문",
            encoding="utf-8",
        )

    def test_card_description_ending(self):
        path = self.docs / "one.md"
        original = path.read_text(encoding="utf-8")
        for ending in ("찾는다", "보여 준다.", "오간다", "줄일까?"):
            with self.subTest(ending=ending):
                path.write_text(original.replace("[one]", "도구 — " + ending), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "명사형"):
                    build.rebuild()
        path.write_text(original.replace("[one]", "도구 — 오류 재현과 원인 분석"), encoding="utf-8")
        build.rebuild()

    def ids(self):
        payload = self.data.read_text(encoding="utf-8").split(" = ", 1)[1].strip()
        return {d["id"] for d in json.loads(payload[:-1])["docs"]}

    def test_unchanged_build_skips_writes(self):
        with patch.object(Path, "replace", side_effect=AssertionError):
            doc, = build.rebuild()
        self.assertEqual(doc["title"], "[one]")
        self.assertEqual(doc["checked"], doc["date"])
        self.assertEqual(doc["released"], "2026-06")

    def test_body_only_change_updates_viewer(self):
        index = self.index.read_bytes()
        with (self.docs / "one.md").open("a", encoding="utf-8") as doc:
            doc.write("\n새 본문")
        build.rebuild()
        self.assertIn("새 본문", self.data.read_text(encoding="utf-8"))
        self.assertEqual(self.index.read_bytes(), index)

    def test_tags_and_search_terms_stay_separate(self):
        self.add_doc("two", "tags: [에이전트메모리, 에이전트 메모리, mcp]\nkeywords: [기억, 노트]\n")
        build.rebuild()
        payload = json.loads(self.data.read_text(encoding="utf-8").split(" = ", 1)[1].strip()[:-1])
        doc = next(d for d in payload["docs"] if d["id"] == "two")
        self.assertEqual(doc["tags"], ["에이전트 메모리", "MCP"])
        self.assertEqual(doc["keywords"], ["기억", "노트"])
        self.assertIn("에이전트 메모리", payload["tagGroups"]["에이전트"])
        index = self.index.read_text(encoding="utf-8")
        self.assertIn("태그: 에이전트 메모리, MCP\n", index)
        self.assertIn("검색어: 기억, 노트", index)

    def test_unknown_and_excess_tags_preserve_previous_archive(self):
        self.add_doc("two", "tags: [제품 별칭]\n")
        self.add_doc("three", "tags: [MCP, 에이전트 메모리, 지식 관리, RAG]\n")
        with self.assertRaises(ValueError) as ctx:
            build.rebuild()
        self.assertIn("제품 별칭", str(ctx.exception))
        self.assertIn("three.md", str(ctx.exception))
        self.assertEqual(self.ids(), {"one"})

    def test_each_tag_belongs_to_only_one_group(self):
        with self.assertRaisesRegex(ValueError, "중복"):
            build.tag_catalog({"지식": ["RAG"], "검색": ["rag"]})

    def test_corrupt_output_is_rebuilt(self):
        self.data.write_bytes(b"\xff")
        build.rebuild()
        self.assertEqual(self.ids(), {"one"})

    def test_invalid_input_preserves_both_outputs(self):
        before = self.index.read_bytes(), self.data.read_bytes()
        self.add_doc("two", "checked: 2026-02-29\n")
        (self.docs / "img/two/cover.png").unlink()
        with self.assertRaises(ValueError) as ctx:
            build.rebuild()
        self.assertIn("checked", str(ctx.exception))
        self.assertIn("cover", str(ctx.exception))
        self.assertEqual(before, (self.index.read_bytes(), self.data.read_bytes()))

    def test_cover_must_belong_to_document(self):
        self.add_doc("two")
        path = self.docs / "two.md"
        original = path.read_text(encoding="utf-8")
        for invalid in ("https://example.org/image.jpg", "img/one/cover.png", "img/two/../one/cover.png"):
            with self.subTest(cover=invalid):
                path.write_text(original.replace("img/two/cover.png", invalid), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "cover"):
                    build.rebuild()
                self.assertEqual(self.ids(), {"one"})

    def test_publish_uses_remaining_sources_before_cleanup(self):
        self.add_doc("two")
        build.rebuild()
        for name in ("index.html", "favicon.svg", "README.md", "docs/img/default-cover.svg"):
            (self.root / name).write_bytes(b"static")
        (self.root / "vendor").mkdir()
        (self.docs / "one.md").unlink()
        self.assertEqual(self.ids(), {"one", "two"})
        build.publish_site()
        site = self.root / "dist"
        self.assertEqual(self.ids(), {"two"})
        self.assertEqual((site / "data.js").read_bytes(), self.data.read_bytes())
        self.assertNotIn("docs/one.md", (site / "INDEX.md").read_text(encoding="utf-8"))
        self.assertFalse((site / "docs/img/one").exists())
        self.assertTrue((site / "docs/img/two/cover.png").is_file())
        self.assertTrue((site / "docs/two.md").is_file())
        self.assertTrue((self.docs / "img/one/cover.png").is_file())

    def test_missing_docs_does_not_clear_archive(self):
        self.docs.rename(self.root / "moved")
        with self.assertRaises(ValueError):
            build.rebuild()
        self.assertEqual(self.ids(), {"one"})

    def test_failed_image_move_restores_document(self):
        rename = Path.rename

        def fail_image(path, target):
            if path == self.docs / "img/one":
                raise PermissionError("img")
            return rename(path, target)

        with patch.object(Path, "rename", fail_image), self.assertRaises(PermissionError):
            serve.delete_doc("one")
        self.assertTrue((self.docs / "one.md").is_file())
        self.assertTrue((self.docs / "img/one/cover.png").is_file())
        self.assertEqual(self.ids(), {"one"})
        self.assertEqual(list(self.trash.iterdir()), [])

    def test_second_replace_failure_restores_files_and_indexes(self):
        before = self.index.read_bytes(), self.data.read_bytes()
        replace = Path.replace

        def fail_data(path, target):
            if target == self.data:
                raise PermissionError("data.js")
            return replace(path, target)

        with patch.object(Path, "replace", fail_data), self.assertRaises(PermissionError):
            serve.delete_doc("one")
        self.assertTrue((self.docs / "one.md").is_file())
        self.assertEqual((self.docs / "img/one/cover.png").read_bytes(), b"cover")
        self.assertEqual(before, (self.index.read_bytes(), self.data.read_bytes()))
        self.assertEqual(list(self.trash.iterdir()), [])

    def test_concurrent_deletes_keep_the_remaining_document(self):
        self.add_doc("two")
        self.add_doc("three")
        build.rebuild()
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(serve.delete_doc, ["one", "two"]))
        self.assertEqual(self.ids(), {"three"})
        self.assertEqual(self.index.read_text(encoding="utf-8"), build.render_index_md(build.load_docs()[0]))
        for slug in ("one", "two"):
            folder, = self.trash.glob(f"*-{slug}")
            self.assertTrue((folder / f"{slug}.md").is_file())
            self.assertTrue((folder / "img/cover.png").is_file())

    def start_server(self):
        server = serve.ThreadingHTTPServer(("127.0.0.1", 0), serve.Handler)
        self.port = server.server_port
        self.addCleanup(server.server_close)
        thread = Thread(target=server.serve_forever, args=(0.02,))
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(server.shutdown)

    def request(self, method, path, body=None, headers=None):
        conn = HTTPConnection("127.0.0.1", self.port, timeout=3)
        try:
            conn.request(method, path, body, headers or {})
            response = conn.getresponse()
            return response.status, response.read()
        finally:
            conn.close()

    def test_static_files_and_private_directories(self):
        (self.root / "index.html").write_bytes(b"viewer")
        (self.root / "build.py").write_bytes(b"private")
        serve.delete_doc("one")
        self.start_server()
        self.assertEqual(self.request("GET", "/?test=1"), (200, b"viewer"))
        self.assertEqual(self.request("GET", "/data.js")[0], 200)
        deleted = next(self.trash.glob("*/one.md")).relative_to(self.root).as_posix()
        for path in ("/build.py", "/docs/", "/" + deleted, "/%5F" + deleted[1:]):
            for method in ("GET", "HEAD"):
                self.assertEqual(self.request(method, path)[0], 404)

    def test_delete_api(self):
        self.start_server()
        endpoint = "/api/delete"
        headers = {"X-Archive": "1", "Content-Type": "application/json"}
        valid = b'{"id":"one"}'
        self.assertEqual(self.request("POST", endpoint, valid)[0], 403)
        for body in (b"{", b"[]", b'{"id":1}', b'{"id":"one\\n"}', b"x" * 4097):
            self.assertEqual(self.request("POST", endpoint, body, headers)[0], 400)
        self.assertEqual(self.ids(), {"one"})
        self.assertEqual(self.request("POST", endpoint, valid, headers)[0], 200)
        self.assertEqual(self.ids(), set())
        self.assertEqual(self.request("POST", endpoint, valid, headers)[0], 404)
