from search import search as bm25_search
from search_embed import search as embed_search


def search(question, k=3, pool=20, c=60):
    scores = {}
    by_id = {}
    for results in (bm25_search(question, k=pool), embed_search(question, k=pool)):
        for rank, chunk in enumerate(results):
            scores[chunk["id"]] = scores.get(chunk["id"], 0) + 1 / (c + rank + 1)
            by_id[chunk["id"]] = chunk
    best = sorted(scores, key=scores.get, reverse=True)[:k]
    return [by_id[i] for i in best]


if __name__ == "__main__":
    for q in ["What does the A* evaluation function f(n) mean?",
              "Explain the four elements of PEAS.",
              "Why is it incorrect to assume industrial AI systems are completely autonomous?"]:
        print(q)
        for c in search(q):
            print("   ", c["id"])