from collections import Counter
from openpyxl import load_workbook

ws = load_workbook("eval/review.xlsx")["Review"]
header = [c.value for c in ws[1]]
rows = [dict(zip(header, ["" if v is None else str(v) for v in r]))
        for r in ws.iter_rows(min_row=2, values_only=True)]

CORRECT = "correct (yes/partly/no)"
UNSUP = "unsupported_facts (yes/no)"

bad = [r["q_no"] for r in rows
       if r[CORRECT].strip() and r[CORRECT].strip().lower() not in ("yes", "partly", "no")]
if bad:
    print("WARNING: these rows have something other than yes/partly/no in the 'correct' column:", bad)

done = [r for r in rows if r[CORRECT].strip().lower() in ("yes", "partly", "no")]
print("Reviewed:", len(done), "of", len(rows))
if not done:
    raise SystemExit("Fill in the 'correct' column first.")

c = Counter(r[CORRECT].strip().lower() for r in done)
print("yes:", c["yes"], "| partly:", c["partly"], "| no:", c["no"])
print(f"Fully correct: {c['yes']}/{len(done)} = {c['yes'] / len(done):.0%}")
print(f"Correct or partly: {c['yes'] + c['partly']}/{len(done)} = "
      f"{(c['yes'] + c['partly']) / len(done):.0%}")

unsupported = [r["q_no"] for r in done if r[UNSUP].strip().lower() == "yes"]
print("Answers with unsupported facts:", unsupported)

no_cite = [r["q_no"] for r in done if r["cites_a_key_page"] == "no"]
print("Did not cite a key page:", no_cite)

print("\nQuestions marked no or partly:")
for r in done:
    if r[CORRECT].strip().lower() in ("no", "partly"):
        print(f"Q{r['q_no']} [{r[CORRECT]}] {r['notes']}")