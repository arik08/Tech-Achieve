"""docs/*.md 를 읽어 뷰어용 data.js 와 AI용 INDEX.md 를 만든다.

사용법:  python build.py
외부 라이브러리 없이 표준 라이브러리만 쓴다.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from datetime import date, datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote as decode_url

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
REQUIRED = ("title", "category", "date", "summary")
LIST_KEYS = ("tags", "keywords", "links")
TAG_GROUPS = json.loads(Path(__file__).with_name("tag_groups.json").read_text(encoding="utf-8"))


def tag_key(tag: str) -> str:
    return "".join(tag.casefold().split())


def tag_catalog(groups: dict) -> dict[str, str]:
    """같은 태그가 서로 다른 묶음에 들어가거나 표기만 달라지는 것을 막는다."""
    catalog = {}
    for group, tags in groups.items():
        if not isinstance(tags, list) or not tags:
            raise ValueError(f"tag_groups.json: {group}의 태그 목록을 확인하세요")
        for tag in tags:
            key = tag_key(tag)
            if not key or key in catalog:
                raise ValueError(f"tag_groups.json: 비어 있거나 중복된 태그 ({tag})")
            catalog[key] = tag
    return catalog


def parse_front_matter(text: str) -> tuple[dict, str]:
    """맨 위 --- 블록을 읽는다. 지원 형식: `key: 값`, `key: [a, b]`, `key:` 뒤의 `- 항목` 목록."""
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"---[ \t]*\r?\n(.*?)^---[ \t]*(?:\r?\n|\Z)", text, re.S | re.M)
    if not m:
        return {}, text
    meta: dict = {}
    key = None
    for raw in m.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        item = re.match(r"\s+-\s+(.*)$", raw) or (re.match(r"-\s+(.*)$", raw) if key else None)
        if item and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(unquote(item.group(1)))
            continue
        kv = re.match(r"([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if not kv:
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if key in LIST_KEYS and val.startswith("[") and val.endswith("]"):
            meta[key] = [unquote(v) for v in val[1:-1].split(",") if v.strip()]
        elif val == "":
            meta[key] = []
        else:
            meta[key] = unquote(val)
    return meta, text[m.end():]


def unquote(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    return s


def parse_links(items) -> list[dict]:
    """`이름 | URL` 형식. 이름이 없으면 URL만으로도 받는다."""
    out = []
    for it in items if isinstance(items, list) else []:
        if "|" in it:
            label, url = (p.strip() for p in it.split("|", 1))
        else:
            label, url = "", it.strip()
        if url:
            out.append({"label": label or url, "url": url})
    return out


def valid_date(value: str, partial: bool = False) -> bool:
    if partial and re.fullmatch(r"\d{4}(-\d{2})?", value):
        value += "-01-01" if len(value) == 4 else "-01"
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def image_exists(src: str) -> bool:
    if re.match(r"(https?:)?//|data:", src, re.I):
        return True
    path = DOCS / decode_url(re.split(r"[?#]", src, maxsplit=1)[0])
    try:
        path.resolve().relative_to(DOCS.resolve())
    except (ValueError, OSError, RuntimeError):
        return False
    return path.is_file()


def load_docs() -> tuple[list[dict], list[str]]:
    docs, problems = [], []
    catalog = tag_catalog(TAG_GROUPS)
    if not DOCS.is_dir():
        return [], ["docs 폴더가 없습니다"]
    for path in sorted(DOCS.glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8-sig"))
        slug = path.stem
        for k, value in meta.items():
            if k not in LIST_KEYS and isinstance(value, list):
                if value:
                    problems.append(f"{path.name}: `{k}`에는 값 하나만 적어 주세요")
                meta[k] = ""
        for k in REQUIRED:
            if not meta.get(k):
                problems.append(f"{path.name}: `{k}` 가 비어 있습니다")
        description = meta.get("title", "").partition(" — ")[2]
        if re.search(r"(?:[가-힣]다|할까|일까|줄까|일까요|해요|세요)[.!?…。！？\s]*$", description):
            problems.append(f"{path.name}: 카드 설명을 명사형으로 끝내세요 ({description})")
        for k in ("date", "checked", "released"):
            if meta.get(k) and not valid_date(meta[k], partial=k == "released"):
                problems.append(f"{path.name}: `{k}` 날짜를 확인하세요 ({meta[k]})")
        for k in LIST_KEYS:
            if isinstance(meta.get(k), str):
                meta[k] = [meta[k]] if meta[k] else []
        tags = []
        for raw in meta.get("tags", []):
            tag = catalog.get(tag_key(raw))
            if not tag:
                problems.append(f"{path.name}: '{raw}'을 keywords로 옮기거나 tag_groups.json에 등록하세요")
            elif tag not in tags:
                tags.append(tag)
        if len(tags) > 3:
            problems.append(f"{path.name}: 주제 태그는 3개까지 고르고 나머지는 keywords에 적어 주세요")
        cover = meta.get("cover", "") or ""
        if cover:
            if cover != "img/default-cover.svg" and not re.fullmatch(rf"img/{re.escape(slug)}/[^/\\?#]+", cover):
                problems.append(f"{path.name}: cover는 img/{slug}/ 안에 저장하세요")
            elif not image_exists(cover):
                problems.append(f"{path.name}: cover 파일이 없습니다 ({cover})")
        for src in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", body):
            if not image_exists(src):
                problems.append(f"{path.name}: 이미지 파일이 없습니다 ({src})")
        docs.append({
            "id": slug,
            "path": f"docs/{path.name}",
            "title": meta.get("title") or slug,
            "category": meta.get("category") or "미분류",
            "tags": tags,
            "keywords": list(dict.fromkeys(meta.get("keywords", []))),
            "date": str(meta.get("date") or ""),
            "released": str(meta.get("released") or ""),
            "checked": str(meta.get("checked") or meta.get("date") or ""),
            "summary": meta.get("summary") or "",
            "cover": cover,
            "origin": meta.get("origin") or "",
            "links": parse_links(meta.get("links")),
            "body": body.strip(),
        })
    docs.sort(key=lambda d: (d["checked"], d["date"], d["id"]), reverse=True)  # 최근에 확인한 문서가 먼저
    return docs, problems


def render_data_js(docs: list[dict], generated: str) -> str:
    payload = {"generated": generated, "docs": docs, "tagGroups": TAG_GROUPS}
    text = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return "// build.py 가 만든 파일입니다. 직접 고치지 마세요.\nwindow.ARCHIVE = " + text + ";\n"


def render_index_md(docs: list[dict]) -> str:
    by_cat: dict[str, list[dict]] = {}
    for d in docs:
        by_cat.setdefault(d["category"], []).append(d)
    lines = [
        "# 색인",
        "",
        "build.py 가 만든 파일입니다. 직접 고치지 마세요.",
        f"문서 {len(docs)}건, 분류 {len(by_cat)}개. 한 줄에 문서 하나이며, 자세한 내용은 연결된 md 파일에 있습니다.",
        "",
    ]
    for cat in sorted(by_cat):
        lines += [f"## {cat} ({len(by_cat[cat])})", ""]
        for d in by_cat[cat]:
            lines.append(f"- [{d['title']}]({d['path']}) · 공개 {d['released'] or '시기 미확인'} · 확인 {d['checked']} · 보관 {d['date']}")
            if d["summary"]:
                lines.append(f"  - 요약: {d['summary']}")
            if d["tags"]:
                lines.append(f"  - 태그: {', '.join(d['tags'])}")
            if d["keywords"]:
                lines.append(f"  - 검색어: {', '.join(d['keywords'])}")
            if d["links"]:
                lines.append("  - 링크: " + " · ".join(f"[{l['label']}]({l['url']})" for l in d["links"]))
        lines.append("")
    return "\n".join(lines)


def outputs_current(index: Path, data: Path, index_text: str, docs: list[dict]) -> bool:
    """내용이 같으면 서버를 다시 열어도 갱신 시각과 파일을 그대로 둔다."""
    try:
        if index.read_text(encoding="utf-8") != index_text:
            return False
        previous = data.read_text(encoding="utf-8")
    except (FileNotFoundError, UnicodeDecodeError):
        return False
    stamp = re.search(r'window\.ARCHIVE = \{"generated": "([0-9 :-]+)"', previous)
    return stamp is not None and previous == render_data_js(docs, stamp[1])


def write_outputs(docs: list[dict]) -> None:
    index, data = ROOT / "INDEX.md", ROOT / "data.js"
    index_text = render_index_md(docs)
    if outputs_current(index, data, index_text, docs):
        return

    # 두 파일을 모두 준비한 다음 교체한다. 두 번째 교체가 실패하면 첫 파일도 되돌린다.
    with TemporaryDirectory(dir=ROOT) as tmp:
        staged = Path(tmp)
        new_index, new_data = staged / index.name, staged / data.name
        backup = staged / "previous.md"
        new_index.write_text(index_text, encoding="utf-8")
        new_data.write_text(render_data_js(docs, datetime.now().strftime("%Y-%m-%d %H:%M")), encoding="utf-8")
        if index.is_file():
            backup.write_bytes(index.read_bytes())
        new_index.replace(index)
        try:
            new_data.replace(data)
        except OSError:
            if backup.exists():
                backup.replace(index)
            else:
                index.unlink()
            raise


def rebuild() -> list[dict]:
    docs, problems = load_docs()
    if problems:
        raise ValueError("\n".join(f"확인 필요: {p}" for p in problems))
    write_outputs(docs)
    return docs


def publish_site() -> list[dict]:
    """GitHub에서 문서만 지운 직후에도 현재 남은 자료만 내보낸다."""
    docs = rebuild()
    site = ROOT / "dist"
    site.mkdir()
    for name in ("index.html", "favicon.svg", "data.js", "INDEX.md", "README.md"):
        shutil.copyfile(ROOT / name, site / name)
    shutil.copytree(ROOT / "vendor", site / "vendor")
    images = site / "docs" / "img"
    images.mkdir(parents=True)
    shutil.copyfile(DOCS / "img/default-cover.svg", images / "default-cover.svg")
    for doc in docs:
        shutil.copyfile(ROOT / doc["path"], site / doc["path"])
        folder = DOCS / "img" / doc["id"]
        if folder.is_dir():
            shutil.copytree(folder, images / doc["id"])
    return docs


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        docs = publish_site() if "--publish" in sys.argv else rebuild()
    except (ValueError, OSError) as error:
        print(error)
        return 1
    cats = sorted({d["category"] for d in docs})
    print(f"문서 {len(docs)}건, 분류 {len(cats)}개: {', '.join(cats) or '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
