# Study Buddy RAG

A question-answering system over my college AI course slides (5 units, 524 pages),
with a built-in accuracy test. It finds the right slides, writes an answer only from
them, and says "NOT IN THE NOTES" when the slides don't contain the answer.

I built it to understand each step of retrieval-augmented generation (RAG) and to
measure what works, instead of trusting a demo.

## Results at a glance
- 4 search methods compared on 42 questions: keyword search 76%, embeddings 86%.
- Reranking and hybrid search did not beat embeddings alone.
- The answer step refused 8/8 questions that are not in the notes, after one prompt fix.
- 13 of 42 answers added details that are not in the slides.

## How it works
```
PDF slides -> one chunk per page -> search -> top 5 pages -> AI model -> answer
                                                          or "NOT IN THE NOTES"
```

## Retrieval: which search finds the right page?
A question counts as found if any correct page is in the top 3 results.

| Method | Score | Normal | Tricky | Multi-hop | Search time |
|---|---|---|---|---|---|
| BM25 (keywords) | 32/42 = 76% | 26/33 | 5/7 | 1/2 | 0.00 s |
| Embeddings (meaning) | 36/42 = 86% | 29/33 | 5/7 | 2/2 | 0.01 s |
| Hybrid (both, equal weight) | 34/42 = 81% | 28/33 | 5/7 | 1/2 | 0.01 s |
| Reranking (embeddings, then a second model) | 36/42 = 86% | 30/33 | 4/7 | 2/2 | 0.54 s |

Embeddings with more pages: top 3 = 86%, top 5 = 90%, top 10 = 95%.
BM25 with only the single best page: 57%.

Reranking gave the same score as embeddings but is about 50 times slower, so embeddings
are the default. With 42 questions, one question is about 2.4 percentage points, so
small gaps may be luck.

### Why the keyword search failed
(paste your failure table here)

## Answer step
Model: openai/gpt-oss-20b on Groq. The 5 best pages are given to the model, which must
answer only from them.

| Prompt version | No-answer questions refused | Normal questions wrongly refused |
|---|---|---|
| v1 (first prompt) | 7/8 | 0 |
| v2 (stricter prompt) | 8/8 | 1 (Q29) |

- v1 failed Q13: the slides only name DeepMind in a title, but the bot wrote a
  paragraph from its own memory and cited the title page.
- v2 was written after I saw that failure, so its 8/8 is not a clean result.
- Q29 was refused because the page with the answer was not in the top 5.

Quality of the 42 answers, rated by hand: 38 correct, 3 partly correct, 1 wrong.
I used an AI second opinion as a starting point and checked the problem cases against
the slide text.

## Key findings
- Embeddings fix questions where the words differ from the slide ("completely autonomous"
  vs "human oversight") but can be fooled by number words ("four elements" matched
  "four queens").
- Short title and outline slides often win in keyword search.
- 13 of 42 answers added details that are not in the slides, 4 of them major
  (invented examples). "Maximize throughput" appears in 3 answers but is not in the slides.
- Weak answers happened when the page with the answer was not among the 5 retrieved pages.

## Decisions
See [DECISIONS.md](DECISIONS.md) for why each choice was made and what I rejected.

## Automatic test
A GitHub Action runs on every push. It uses a small sample (12 pages, 10 questions) of
AI-generated text on common AI topics, not my course slides, and fails if keyword
retrieval drops below 80%. It only checks that nothing broke. The full evaluation
runs locally.

## How to run
1. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`
2. Put your PDFs in `data/` as `unit1.pdf` ... `unit5.pdf`
3. `python src/extract.py`, `python src/chunk.py`, `python src/embed.py`
4. `python src/run_eval.py embed` to score a method (`bm25`, `embed`, `hybrid`, `rerank`)
5. For the answer step: copy `.env.example` to `.env`, add a Groq key, then
   `python src/answer.py`

The course slides are my teacher's material and are not in this repository.

## Limitations
- Only 50 questions, written by me. Treat the scores as a smoke test, not a benchmark.
- The retrieval score is lenient: any one correct page counts.
- The automatic citation check undercounts, because the model sometimes writes "p123"
  instead of "unit2.pdf-p123".
- One answer model and one prompt were tested.
- Page-level chunks: some answers sit on pages that mix two ideas.

## Next steps
- Semantic chunking (cut where the topic changes, not at page ends).
- Ask the model for one fixed citation format.
- Replace numpy with a vector database such as Chroma if the data grows.