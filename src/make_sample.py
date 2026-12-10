import json
import re
from openpyxl import Workbook

UNIT_ROMAN = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V"}

# 1. pages: "## unit1 p1" followed by the text of that page
text = open("sample/pages.md", encoding="utf-8").read()
chunks = []
for block in re.split(r"^## ", text, flags=re.M)[1:]:
    header, _, body = block.partition("\n")
    unit, page = re.match(r"unit(\d) p(\d+)", header.strip()).groups()
    chunks.append({"id": f"unit{unit}.pdf-p{page}", "file": f"unit{unit}.pdf",
                   "page": int(page), "text": body.strip()})
with open("sample/chunks_page.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

# 2. questions: "Question | unit number | page numbers"
wb = Workbook()
ws = wb.active
ws.title = "Answer Key"
ws.append(["Q No.", "Question", "Type", "Unit", "PDF pages"])
n = 0
for line in open("sample/questions.txt", encoding="utf-8"):
    if not line.strip() or line.startswith("#"):
        continue
    question, unit, pages = [x.strip() for x in line.split("|")]
    n += 1
    ws.append([n, question, "Normal", UNIT_ROMAN[unit], pages])
wb.save("sample/answer_key.xlsx")
print(f"Made {len(chunks)} sample pages and {n} questions.")