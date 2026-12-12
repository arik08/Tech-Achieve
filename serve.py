"""보관함을 로컬 서버로 연다. 이 방식으로 열어야 뷰어에서 문서를 지울 수 있다.

사용법:  python serve.py [포트]      (기본 8765, 이 PC에서만 접속 가능)
지운 문서는 없애지 않고 _trash/ 폴더로 옮긴다.
"""
from __future__ import annotations

import json
import re
import sys
import webbrowser
from contextlib import ExitStack
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

import build

SLUG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
DELETE_LOCK = Lock()
PUBLIC_FILES = {"index.html", "data.js", "favicon.svg", "INDEX.md", "README.md"}


class MissingDocument(FileNotFoundError):
    pass


def delete_doc(slug: str) -> None:
    # 다른 삭제 요청이 중간 상태를 색인에 기록하지 않도록 이동부터 빌드까지 묶는다.
    with DELETE_LOCK, ExitStack() as rollback:
        src = build.DOCS / f"{slug}.md"
        if not SLUG.fullmatch(slug) or not src.is_file():
            raise MissingDocument(slug)
        dest = build.ROOT / "_trash" / f"{datetime.now():%Y%m%d-%H%M%S-%f}-{slug}"
        dest.mkdir(parents=True)
        rollback.callback(dest.rmdir)
        src.rename(dest / src.name)
        rollback.callback((dest / src.name).rename, src)
        img = build.DOCS / "img" / slug
        if img.is_dir():
            img.rename(dest / "img")
            rollback.callback((dest / "img").rename, img)
        build.rebuild()
        rollback.pop_all()


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(build.ROOT), **kw)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, code: int, obj: dict) -> None:
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/ping":
            return self.send_json(200, {"ok": True})
        try:
            super().do_GET()
        except ConnectionError:
            # 필터를 바꾸거나 탭을 닫으면 브라우저가 이미지 전송을 취소할 수 있다.
            self.close_connection = True

    def send_head(self):
        # GET과 HEAD 모두 실제 파일 경로를 기준으로 뷰어에 필요한 파일만 제공한다.
        if self.path.split("?")[0] == "/":
            self.path = "/index.html"
        try:
            path = Path(self.translate_path(self.path)).resolve()
            relative = path.relative_to(build.ROOT)
            allowed = path.is_file() and (
                relative.as_posix() in PUBLIC_FILES or relative.parts[0] in {"docs", "vendor"}
            )
        except (ValueError, OSError, RuntimeError):
            allowed = False
        if not allowed:
            return self.send_error(404)
        return super().send_head()

    def do_POST(self):
        if self.path != "/api/delete":
            return self.send_error(404)
        # 다른 웹사이트가 이 주소로 몰래 요청하지 못하게, 뷰어만 붙이는 머리말을 요구한다
        host = self.headers.get("Host", "")
        if self.headers.get("X-Archive") != "1" or not re.match(r"^(localhost|127\.0\.0\.1)(:\d+)?$", host):
            return self.send_json(403, {"ok": False, "error": "허용되지 않은 요청"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 4096:
                raise ValueError
            body = json.loads(self.rfile.read(length))
            slug = body.get("id") if isinstance(body, dict) else None
            if not isinstance(slug, str) or not SLUG.fullmatch(slug):
                raise ValueError
        except (ValueError, RecursionError):
            return self.send_json(400, {"ok": False, "error": "삭제할 문서 ID를 확인하세요"})
        try:
            delete_doc(slug)
        except MissingDocument:
            return self.send_json(404, {"ok": False, "error": "문서를 찾을 수 없습니다"})
        except (ValueError, OSError) as error:
            self.log_error("%s", error)
            return self.send_json(500, {"ok": False, "error": "문서 이동 또는 색인 갱신에 실패했습니다. 서버 로그를 확인하세요."})
        self.send_json(200, {"ok": True})

    def log_message(self, fmt, *args):
        if self.command == "POST":
            super().log_message(fmt, *args)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if a != "--no-open"]
    port = int(args[0]) if args else 8765
    with ThreadingHTTPServer(("127.0.0.1", port), Handler) as server:
        try:
            build.rebuild()
        except (ValueError, OSError) as error:
            sys.exit(str(error))
        url = f"http://localhost:{server.server_port}/"
        print(f"보관함: {url}  (끝내려면 Ctrl+C)")
        if "--no-open" not in sys.argv:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
