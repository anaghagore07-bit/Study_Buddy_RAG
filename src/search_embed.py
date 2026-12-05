import json
import numpy as np
from sentence_transformers import SentenceTransformer

with open("data/chunks_page.json", encoding="utf-8") as f:
    chunks = json.load(f)

embeddings = np.load("data/embeddings_page.npy")
model = SentenceTransformer("all-MiniLM-L6-v2")


def search(question, k=3):
    q = model.encode(question, normalize_embeddings=True)
    scores = embeddings @ q
    top = np.argsort(-scores)[:k]
    return [chunks[i] for i in top]


if __name__ == "__main__":
    for q in ["What does the A* evaluation function f(n) mean?",
              "Explain the four elements of PEAS.",
              "Why is it incorrect to assume industrial AI systems are completely autonomous?"]:
        print(q)
        for c in search(q):
            print("   ", c["id"])