"""Mở bảng kết quả và vết sự kiện đã ghi bằng thư viện chuẩn Python."""

import argparse
import csv
import json
import re
import tempfile
import webbrowser
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "04_Du_lieu_thuc_nghiem"


def table(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def render(destination):
    records = table("Quan_sat.csv")
    headers = list(records[0])
    events = {}
    for event in table("Su_kien_B2.csv"):
        events.setdefault(event.pop("id"), []).append(event)
    dataset = {
        "headers": headers,
        "rows": [[r[k] for k in headers] for r in records],
        "events": events,
    }
    safe_json = json.dumps(dataset, ensure_ascii=False, separators=(",", ":")).replace(
        "<", "\\u003c"
    )
    template = (HERE / "giao_dien.html").read_text(encoding="utf-8")
    destination.write_text(
        re.sub(r"/\*DU_LIEU\*/\s*null", lambda _: safe_json, template, count=1),
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export", type=Path, metavar="HTML", help="Xuất một bản HTML tự chứa"
    )
    args = parser.parse_args()
    if args.export:
        render(args.export)
    else:
        with tempfile.NamedTemporaryFile(
            prefix="ipi-", suffix=".html", delete=False
        ) as page:
            output = Path(page.name)
        render(output)
        print(output.as_uri())
        webbrowser.open(output.as_uri())
