import json
import numpy as np
from sentence_transformers import SentenceTransformer

with open("data/chunks_page.json", encoding="utf-8") as f:
    chunks = json.load(f)

model = SentenceTransformer("all-MiniLM-L6-v2")
texts = [c["text"] for c in chunks]
embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)

print("Embedding shape:", embeddings.shape)
np.save("data/embeddings_page.npy", embeddings)
print("Saved data/embeddings_page.npy")

a, b, c = model.encode(
    ["The system needs human oversight",
     "AI should not be completely autonomous",
     "Fresh bread is baked in an oven"],
    normalize_embeddings=True,
)
print("oversight vs autonomous:", float(a @ b))
print("oversight vs bread:", float(a @ c))