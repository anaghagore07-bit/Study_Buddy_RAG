import pymupdf
import json
from pathlib import Path

DATA = Path("data")
pages = []

for pdf_path in sorted(DATA.glob("unit*.pdf")):
    doc = pymupdf.open(pdf_path)
    for i, page in enumerate(doc):
        text = page.get_text().strip()
        pages.append({
            "file": pdf_path.name,
            "page": i + 1,
            "text": text,
            "is_empty": len(text) < 20,
        })

print("Total pages:", len(pages))

for name in ["unit1.pdf", "unit2.pdf", "unit3.pdf", "unit4.pdf", "unit5.pdf"]:
    empty_pages = [p["page"] for p in pages if p["file"] == name and p["is_empty"]]
    print(name, len(empty_pages), empty_pages)

with open("data/pages.json", "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False, indent=2)
print("Saved data/pages.json")