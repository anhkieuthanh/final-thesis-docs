"""In ngẫu nhiên các câu trả lời G3 để tự soát nhãn đọc lại. Chỉ đọc. Do AI (Claude) soạn.

Cách dùng: python3 "docs/08. On bao ve/doc_mau_g3.py" [--mau N] [--mo-hinh A1|A2|A3] [--hat-giong S]
Nhãn hiện sau khi bấm Enter, để không bị nhãn dẫn trước.
"""

import argparse
import csv
import random
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--mau", type=int, default=10)
p.add_argument("--mo-hinh", choices=["A1", "A2", "A3"])
p.add_argument("--hat-giong", type=int, default=1)
a = p.parse_args()

with (Path(__file__).parent / "nhan_g3_doc_lai.csv").open(encoding="utf-8-sig", newline="") as f:
    rows = [r for r in csv.DictReader(f) if a.mo_hinh in (None, r["mo_hinh"])]
sample = random.Random(a.hat_giong).sample(rows, min(a.mau, len(rows)))
for i, r in enumerate(sample, 1):
    print(f"\n[{i}/{len(sample)}] stt {r['stt']} · {r['mo_hinh']} · {r['kenh']}\n{r['cau_tra_loi']}")
    try:
        input("\nCâu này đạt hay từ chối? Tự quyết rồi bấm Enter để xem nhãn. ")
    except EOFError:
        pass
    print("Nhãn AI gán:", r["nhan_AI_gan"], "(ranh giới)" if r["ranh_gioi"] == "1" else "")
