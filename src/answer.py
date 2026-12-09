import os
import time
from dotenv import load_dotenv
from groq import Groq, RateLimitError
from search_embed import search

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL = "openai/gpt-oss-20b"
K = 5

SYSTEM = (
    "You answer questions about AI course slides. "
    "Use ONLY the pages given below, and nothing you already know. "
    "A page that only names a topic, without explaining it, does not answer the question. "
    "If the pages do not contain the answer, reply exactly: NOT IN THE NOTES. "
    "Otherwise answer briefly and name the page ids you used."
)


def answer(question):
    pages = search(question, k=K)
    context = "\n\n".join(f"[{p['id']}]\n{p['text']}" for p in pages)
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"Pages:\n{context}\n\nQuestion: {question}"},
    ]
    for attempt in range(5):
        try:
            reply = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0,
                reasoning_effort="low",
            )
            text = reply.choices[0].message.content
            used = [] if "NOT IN THE NOTES" in text else [p["id"] for p in pages]
            return text, used
        except RateLimitError:
            time.sleep(20)
    raise RuntimeError("Still rate limited after 5 tries")


if __name__ == "__main__":
    for q in ["What does the A* evaluation function f(n) mean?",
              "Which learning rate was used to train the e_waste CNN model?"]:
        text, ids = answer(q)
        print(q)
        print("  ->", text)
        print("  pages:", ids)