from openpyxl import load_workbook

ws = load_workbook("eval/review.xlsx")["Review"]
header = [c.value for c in ws[1]]
col = {n: i for i, n in enumerate(header)}
mine = {}
for row in ws.iter_rows(min_row=2, values_only=True):
    mine[row[col["q_no"]]] = (
        str(row[col["correct (yes/partly/no)"]] or "").strip().lower(),
        str(row[col["unsupported_facts (yes/no)"]] or "").strip().lower(),
    )

ai = load_workbook("eval/ai_second_opinion.xlsx")["AI second opinion"]
agree_c = agree_u = total = 0
print("Questions where we disagree:")
for row in ai.iter_rows(min_row=2, values_only=True):
    q, ai_c, ai_u = row[0], row[1], row[2]
    if q not in mine:
        continue
    my_c, my_u = mine[q]
    total += 1
    agree_c += my_c == ai_c
    agree_u += my_u == ai_u
    if my_c != ai_c or my_u != ai_u:
        print(f"Q{q}: you = {my_c}/{my_u} | AI = {ai_c}/{ai_u}")

print(f"\nAgreement on 'correct': {agree_c}/{total}")
print(f"Agreement on 'unsupported facts': {agree_u}/{total}")