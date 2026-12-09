import json
import re

with open("data/chunks_page.json", encoding="utf-8") as f:
    chunks = json.load(f)

# (question, term the bot used that I think is NOT in the slides)
TERMS = [
    (1, "wait time"), (1, "fuel consumption"), (1, "passenger-request|passenger request"),
    (1, "communication system"), (8, "trading"), (17, "x-ray|MRI|CT scan|radiolog"),
    (9, "throughput"), (20, "information set"), (21, "batch size"),
    (21, "quality requirement"), (22, "domain of discourse"), (30, "delivery window"),
    (40, "add list|delete list|add and delete"), (47, "satellite"), (47, "moisture"),
]

for q, term in TERMS:
    hits = [c["id"] for c in chunks if re.search(term, c["text"], re.I)]
    print(f"Q{q:<3} '{term}': ", hits if hits else "NOT FOUND in any slide")