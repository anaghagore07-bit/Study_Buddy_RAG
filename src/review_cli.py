from openpyxl import load_workbook

PATH = "eval/review.xlsx"
CORRECT = "correct (yes/partly/no)"
UNSUP = "unsupported_facts (yes/no)"
MAP = {"y": "yes", "p": "partly", "n": "no"}

wb = load_workbook(PATH)
ws = wb["Review"]
header = [c.value for c in ws[1]]
col = {name: i + 1 for i, name in enumerate(header)}


def ask(prompt, allowed):
    while True:
        a = input(prompt).strip().lower()
        if a in allowed:
            return a
        print("Please type one of:", ", ".join(allowed))


todo = [r for r in range(2, ws.max_row + 1)
        if str(ws.cell(r, col[CORRECT]).value or "").strip().lower()
        not in ("yes", "partly", "no")]
print(len(todo), "rows left to review. Type q at the first question to stop.")

for n, r in enumerate(todo, 1):
    print("\n" + "=" * 70)
    print(f"[{n}/{len(todo)}] Q{ws.cell(r, col['q_no']).value}: "
          f"{ws.cell(r, col['question']).value}")
    print("\nKEY ANSWER:\n" + str(ws.cell(r, col["key_answer"]).value))
    print("\nBOT ANSWER:\n" + str(ws.cell(r, col["bot_answer"]).value))
    print("\nPages cited:", ws.cell(r, col["pages_cited"]).value or "none")

    c = ask("\nCorrect? y = yes, p = partly, n = no, q = quit: ", ["y", "p", "n", "q"])
    if c == "q":
        break
    u = ask("Facts NOT in the key or the slides? y / n: ", ["y", "n"])
    note = input("Note (optional, press Enter to skip): ").strip()

    ws.cell(r, col[CORRECT]).value = MAP[c]
    ws.cell(r, col[UNSUP]).value = "yes" if u == "y" else "no"
    if note:
        ws.cell(r, col["notes"]).value = note
    wb.save(PATH)

print("\nSaved. When all rows are done, run: python src/score_review.py")