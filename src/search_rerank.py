from sentence_transformers import CrossEncoder
from search_embed import search as embed_search

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def search(question, k=3, pool=10):
    candidates = embed_search(question, k=pool)
    pairs = [(question, c["text"]) for c in candidates]
    scores = reranker.predict(pairs)
    order = sorted(range(len(candidates)), key=lambda i: scores[i], reverse=True)
    return [candidates[i] for i in order[:k]]


if __name__ == "__main__":
    for q in ["What does the A* evaluation function f(n) mean?",
              "Explain the four elements of PEAS."]:
        print(q)
        for c in search(q):
            print("   ", c["id"])