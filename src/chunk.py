import json

with open("data/pages.json", encoding="utf-8") as f:
    pages = json.load(f)

chunks = []
for p in pages:
    if p["is_empty"]:
        continue
    chunks.append({
        "id": f'{p["file"]}-p{p["page"]}',
        "file": p["file"],
        "page": p["page"],
        "text": p["text"],
    })

print("Chunks:", len(chunks))
lengths = [len(c["text"]) for c in chunks]
print("Shortest:", min(lengths), "Longest:", max(lengths), "Average:", sum(lengths) // len(lengths))

with open("data/chunks_page.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)
print("Saved data/chunks_page.json")
for c in chunks:
    if c["id"] == "unit2.pdf-p71":
        print(c["text"])