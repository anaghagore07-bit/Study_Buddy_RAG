\- Replaced the damaged unit3.pdf with a working PDF.
\-"Chunking v1: one PDF page is one chunk. Slides are short and each covers one idea, and the answer key uses page numbers. Weakness: some answers are on 2 pages, and title-only pages are tiny. I'll compare this with better methods later."
\-"Search v1: BM25 keyword search. Tokenizer: lowercase letters and digits only, with no stopword removal and no stemming. k = 3. Chosen because it is the simplest baseline with no model needed. Embeddings come later for comparison."
\-"Baseline: page chunks + BM25 keyword search, top 3. Score: X/42. Missed: Q7, Q8, …"
\-"Course slides belong to my teacher, so they are not in the repo. data/ is in .gitignore, and I removed it from the history before the first push. For the automated tests I'll use a small sample of my own text."
## Embeddings v1
- Model: all-MiniLM-L6-v2. It is small (about 90 MB), fast on a laptop CPU, free, and needs no API key. I did not use OpenAI embeddings because they cost money and need a key. A bigger model may be more accurate but slower, so I will test one later.
- Known limit: this model reads only the first 256 word pieces of a text. My longest page is about 1,185 characters, so a few long pages may be cut off.
- Search from scratch first (normalized vectors and a dot product in numpy). A vector database (Chroma) comes after.
## Prediction before running embeddings
- Q8: I expect embeddings to fix it, because "completely autonomous" and "human oversight" mean the same idea in different words. (Note: I had already seen this in the 3 sample queries, so it is not a blind guess.)
- Q1: I expect it to be weaker, because "PEAS" is a rare name and the model may not know it. (Also seen in the sample queries.)
- New guesses (not seen yet):
  - Will fix: Q__ because ...
  - Will break: Q__ because ...
- My guess for the new score: __/42 (the baseline is 32/42)
\-Q32 key: added pages 72–73. They define a CSP and its three components. The original key only had the 4-Queens example. I changed it because the pages truly answer the question, not to raise the score. Both methods were re-run

## Hybrid search v1
- Method: Reciprocal Rank Fusion of BM25 and embeddings. I did not add raw scores because they are on different scales.
- Result: 34/42 = 81%, lower than embeddings alone (36/42).
- Why: equal weight lets BM25's wrong pages push out correct ones.
- I will not tune the weights on these 42 questions, because that would be practising on the exam.

Answer step uses the top 5 pages from embeddings. Chosen from the top-3/5/10 scores (86/90/95%). I will not change this after seeing the answer results."

"Answer model: openai/gpt-oss-20b on Groq, free, fast, small. Fixed before seeing any answer results. A bigger model (gpt-oss-120b) may follow rules better. I'll compare it only if I have a clear reason." Do not try several models and keep the best one on these 50 questions.

Abstention is decided by the answer model, not by the search. The search always returns its best 5 pages, even when nothing is relevant. A similarity threshold could filter weak matches, but I'd have to tune it on the same 50 questions, so I'm not doing that now."

"Answer step v1 (gpt-oss-20b, top-5 pages): 7/8 no-answer questions correctly refused; 0 normal questions wrongly refused. Failure: Q13. The notes only list DeepMind as a case-study title (Unit II p126). The bot wrote an unsupported paragraph from its own knowledge and cited p126."

Keep v2. Reason: its one mistake (Q29) is a safe refusal caused by retrieval. v1's mistake (Q13) was an invented answer with a false citation, which is worse.
Don't change the number of pages (5) now. I'd be tempted to use 10 so that Q29 works, but that would be tuning on a question I've already seen. Write: "Q29: p47 was not in the top 5. Not tuning k on this."
An idea for later: pages like "Learning Objectives" (p3) and "Key Takeaways" (p57) keep showing up in the top 5 without helping. A later experiment could remove such overview pages with a clear rule.