# Study Buddy RAG

A question-answering system over my AI course slides, with a 50-question accuracy test.

## Results

Baseline (page chunks + BM25, top 3): 32/42 = 76%

How the score works: a question counts as correct if any correct page is in the top 3.
The 8 no-answer questions are not scored yet.

Baseline (page chunks + BM25, top 3): 32/42 = 76%

| Q | Top-1 retrieved page | Correct pages | Failure reason |
|---|---|---|---|
| Q7 | Unit II, p. 94 | Unit II, pp. 106–108, 113–117 | Short page – the introductory page contains both technique names but not their explanations or differences. |
| Q8 | Unit I, p. 90 | Unit V, pp. 25, 27, 53, 55, 58 | Different words – the question uses “completely autonomous,” while the correct pages explain human oversight and human-in-the-loop systems. |
| Q9 | Unit V, p. 43 | Unit III, pp. 70–73, 90–92; Unit V, pp. 50–51 | Spread over pages – the answer requires CSP concepts from Unit III and their manufacturing application from Unit V, but retrieval matched only the manufacturing half. |
| Q12 | Unit I, p. 43 | Unit I, pp. 16–17 | Common words won – the ethics page matched words like “four” and “foundational,” but the actual answer about AI disciplines is on pages 16–17. |
| Q21 | Unit V, p. 42 | Unit V, p. 46 | Common words won – the AI lifecycle page matched general terms, but the specific production-planning data inputs are listed on page 46. |
| Q22 | Unit IV, p. 53 | Unit IV, pp. 55–57 | Overview page won – page 53 lists constants, variables and predicates together, so it matched better than the individual explanation pages. |
| Q26 | Unit I, p. 8 | Unit V, pp. 5–6 | Common words won – general AI-related terms matched the introductory AI pages instead of the specific planning explanation. |
| Q38 | Unit II, p. 131 | Unit IV, pp. 58–59 | Common words won – the important-questions page matched generic words, but the actual quantifier explanations are on pages 58–59. |
| Q40 | Unit V, p. 16 | Unit V, pp. 7, 10 | Right topic, wrong page – the Goal Stack Planning page mentions operators and preconditions, but the detailed explanation is on pages 7 and 10. |
| Q50 | Unit V, p. 2 | Unit V, pp. 24, 42, 55 | Short page – the introductory page mentions industrial applications but does not explain the challenges of integrating AI into manufacturing. |


| Method | Score | Normal | Tricky | Multi-hop |
|---|---|---|---|---|
| BM25 (keywords) | 32/42 = 76% | 26/33 | 5/7 | 1/2 |
| Embeddings (meaning) | 36/42 = 86% | (copy from your run) | (copy) | (copy) |
| Hybrid (both, equal weight) | 34/42 = 81% | 28/33 | 5/7 | 1/2 |

"Embeddings fixed the questions where the words were different, like Q8."
"Embeddings once matched 'four elements' with 'four queens' (Q1)."
"Hybrid was worse than embeddings alone. The keyword search was sure about wrong pages, and they pushed correct pages out."

### Key findings

- Short pages win: 4 of the 10 incorrectly retrieved pages are shorter than the median page length (413 characters). Q7 (104), Q50 (234), Q21 (305) and Q9 (319). Short title and outline pages can rank highly in BM25.

- Exam-question pages attract matches: Q38 retrieved an IMPORTANT QUESTIONS page containing generic words such as "Explain" and "What is". These pages may need to be removed during a future cleaning experiment.

"Hybrid search (equal-weight RRF) scored 81%, below embeddings alone (86%). BM25's confident wrong answers pushed correct pages out of the top 3."

Unit V page 61 is a "magnet page." It's the closing slide, and it says "responsible human oversight." It appeared in the top 3 for both Q8 and Q50, even though it only mentions the topic and doesn't explain it. Under my rule, it's not a correct answer for the key.
"Default retriever: embeddings. Reranking has the same accuracy but is about 50 times slower. Hybrid was worse. Not tuning on 42 questions."
"Two questions are not in the top 10 (Q20, Q21). The answer page for Q20 holds two unrelated points. The answer page for Q21 is a bare list with no context. Both suggest that page-level chunks are too coarse, so the next experiment is chunking."