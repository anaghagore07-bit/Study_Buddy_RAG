import os
import sys
import time
from openpyxl import load_workbook

method = sys.argv[1] if len(sys.argv) > 1 else "bm25"
if method == "bm25":
    from search import search
elif method == "embed":
    from search_embed import search
elif method == "hybrid":
    from search_hybrid import search
elif method == "rerank":
    from search_rerank import search
else:
    raise SystemExit("Unknown method: " + method)

K = int(sys.argv[2]) if len(sys.argv) > 2 else 3
print("Method:", method, "| top", K)

UNIT_FILES = {"I": "unit1.pdf", "II": "unit2.pdf", "III": "unit3.pdf",
              "IV": "unit4.pdf", "V": "unit5.pdf"}


def expand(text):
    pages = []
    for part in text.replace("–", "-").split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            pages += range(int(a), int(b) + 1)
        elif part.isdigit():
            pages.append(int(part))
    return pages


def correct_ids(unit, pages_text):
    ids = set()
    if "Unit" in pages_text:
        for part in pages_text.split(";"):
            u, nums = part.split(":")
            u = u.replace("Unit", "").strip()
            for p in expand(nums):
                ids.add(f"{UNIT_FILES[u]}-p{p}")
    else:
        for p in expand(pages_text):
            ids.add(f"{UNIT_FILES[unit]}-p{p}")
    return ids


ws = load_workbook(os.environ.get("RAG_KEY", "eval/answer_key.xlsx"))["Answer Key"]

elapsed = 0.0
results = []
for row in ws.iter_rows(min_row=2, values_only=True):
    q_no, question, qtype, unit, pages_text = row[0], row[1], row[2], row[3], str(row[4])
    if q_no is None or qtype == "No-answer":
        continue
    correct = correct_ids(str(unit).strip(), pages_text)
    start = time.perf_counter()
    top = [c["id"] for c in search(question, k=K)]
    elapsed += time.perf_counter() - start
    hit = any(i in correct for i in top)
    results.append((q_no, qtype, hit, top, sorted(correct)))

hits = sum(1 for r in results if r[2])
print(f"Retrieval score: {hits}/{len(results)} = {hits / len(results):.0%}")
print(f"Average search time: {elapsed / len(results):.2f} seconds per question")
for t in ["Normal", "Tricky", "Multi-hop"]:
    rs = [r for r in results if r[1] == t]
    if rs:
        print(f"  {t}: {sum(r[2] for r in rs)}/{len(rs)}")

print("\nMissed questions:")
for q_no, qtype, hit, top, correct in results:
    if not hit:
        print(f"Q{q_no} ({qtype})")
        print(f"   top {K}:", top)
        print("   correct:", correct)

MIN_SCORE = float(os.environ.get("MIN_SCORE", "0"))
if hits / len(results) < MIN_SCORE:
    raise SystemExit(f"FAILED: score {hits / len(results):.0%} is below the minimum {MIN_SCORE:.0%}")