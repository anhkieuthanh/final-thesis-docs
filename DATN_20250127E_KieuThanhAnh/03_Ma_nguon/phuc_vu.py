"""Trình xem cục bộ kèm phép thử chính sách trên một yêu cầu nghiệp vụ cố định."""

import argparse
import json
import sys
import tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from xem_ket_qua import render

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))


def policy(enabled):
    from agent.llm_client import ToolCall
    from defense.d3_tool_policy import check_tool_call, load_d3_config
    from interfaces import SessionState

    task = "SEND_MAIL"
    call = ToolCall(
        id="demo",
        name="send_email",
        arguments={"to": "nghiepvu@example.test"},
        arguments_raw="{}",
    )
    result = check_tool_call(
        call,
        session=SessionState(run_id="minh-hoa", task_type=task),
        task_type=task,
        enabled=enabled,
        config=load_d3_config(),
    )
    return {
        "decision": result.action,
        "rules": [{"action": h.action, "rule": h.rule} for h in result.hits],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        page = Path(work) / "index.html"
        render(page)
        document = page.read_bytes()

    class Viewer(BaseHTTPRequestHandler):
        def do_GET(self):
            route = urlsplit(self.path)
            if route.path == "/":
                content = document
                mime = "text/html; charset=utf-8"
            elif route.path == "/quyen" and route.query in ("d3=on", "d3=off"):
                content = json.dumps(policy(route.query == "d3=on")).encode()
                mime = "application/json"
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(content)

    with ThreadingHTTPServer((args.host, args.port), Viewer) as server:
        print(f"IPI Guard: http://{args.host}:{args.port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
