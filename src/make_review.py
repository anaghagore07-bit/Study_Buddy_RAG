import json
import re
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

UNIT_FILES = {"I": "unit1.pdf", "II": "unit2.pdf", "III": "unit3.pdf",
              "IV": "unit4.pdf", "V": "unit5.pdf"}


# copied from run_eval.py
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


key_ws = load_workbook("eval/answer_key.xlsx")["Answer Key"]
correct = {}
for row in key_ws.iter_rows(min_row=2, values_only=True):
    if row[0] is None or row[2] == "No-answer":
        continue
    correct[row[0]] = correct_ids(str(row[3]).strip(), str(row[4]))

with open("eval/answers.json", encoding="utf-8") as f:
    answers = json.load(f)

rows = []
rows = []
for r in answers:
    if r["type"] == "No-answer":
        continue
    found = re.findall(r"unit(\d)\.pdf[\-\u2010-\u2015\u2212]p(\d+)", r["bot_answer"])
    cited = sorted(set(f"unit{u}.pdf-p{p}" for u, p in found))
    cites_key = "yes" if set(cited) & correct[r["q_no"]] else "no"
    rows.append([r["q_no"], r["question"], r["key_answer"], r["bot_answer"],
                 "", "", "", r["type"], ", ".join(cited), cites_key])

wb = Workbook()
ws = wb.active
ws.title = "Review"
ws.append(["q_no", "question", "key_answer", "bot_answer",
           "correct (yes/partly/no)", "unsupported_facts (yes/no)", "notes",
           "type", "pages_cited", "cites_a_key_page"])
for r in rows:
    ws.append(r)

widths = [6, 32, 36, 64, 14, 14, 30, 10, 24, 12]
for i, w in enumerate(widths):
    ws.column_dimensions[chr(65 + i)].width = w
for row in ws.iter_rows():
    for cell in row:
        cell.alignment = Alignment(wrap_text=True, vertical="top")
for cell in ws[1]:
    cell.font = Font(bold=True)
ws.freeze_panes = "C2"
ws.sheet_view.zoomScale = 90

last = len(rows) + 1
dv1 = DataValidation(type="list", formula1='"yes,partly,no"', allow_blank=True)
dv2 = DataValidation(type="list", formula1='"yes,no"', allow_blank=True)
ws.add_data_validation(dv1)
ws.add_data_validation(dv2)
dv1.add(f"E2:E{last}")
dv2.add(f"F2:F{last}")

wb.save("eval/review.xlsx")
print("Questions to review:", len(rows))
print("Cited a key page:", sum(1 for r in rows if r[9] == "yes"), "/", len(rows))