from openpyxl import load_workbook

review = load_workbook("eval/review.xlsx")
rs = review["Review"]
header = [c.value for c in rs[1]]
col = {n: i + 1 for i, n in enumerate(header)}

ai = load_workbook("eval/ai_second_opinion.xlsx")["AI second opinion"]
opinion = {}
for row in ai.iter_rows(min_row=2, values_only=True):
    opinion[row[0]] = {"correct": row[1], "unsupported": row[2], "reason": row[4]}

added = 0
for r in range(2, rs.max_row + 1):
    q = rs.cell(r, col["q_no"]).value
    o = opinion.get(q)
    if not o:
        continue
    needs_note = o["correct"] != "yes" or o["unsupported"] == "yes"
    cell = rs.cell(r, col["notes"])
    if needs_note and not cell.value:
        cell.value = "AI draft: " + o["reason"]
        added += 1

review.save("eval/review.xlsx")
print("Draft notes added:", added)