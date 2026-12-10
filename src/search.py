import json
import os
import re
from rank_bm25 import BM25Okapi

DATA = os.environ.get("RAG_DATA", "data")


def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


with open(os.path.join(DATA, "chunks_page.json"), encoding="utf-8") as f:
    chunks = json.load(f)

bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])


def search(question, k=3):
    scores = bm25.get_scores(tokenize(question))
    top = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True)[:k]
    return [chunks[i] for i in top]


if __name__ == "__main__":
    for q in ["What does the A* evaluation function f(n) mean?",
              "Explain the four elements of PEAS.",
              "Why does the 4-Queens CSP not require an explicit row constraint?"]:
        print(q)
        for c in search(q):
            print("   ", c["id"])