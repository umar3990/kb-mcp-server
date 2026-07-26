# Evals

`run_evals.py` runs a fixed set of queries (`dataset.py`) against the real `search_knowledge_base` tool — real Postgres, real local Ollama embeddings, no mocks. This is deliberately separate from `tests/` (mocked, fast, part of CI on every PR): evals need live services and are run manually/periodically, not on every push, and their output is a results report checked into the repo rather than a pass/fail gate.

```
python3 -m evals.run_evals
```

Writes `evals/RESULTS.md`.

## Current result: 9/9 top-1, and why that's not the whole story

The current dataset scores perfectly, including the numeric-lookup case (`"How much storage does the device have?"`) that's flagged in `dataset.py` as a typically weak spot for semantic search. That's not because the system handles numeric lookups well — it's because **each seeded document is short enough to be exactly one chunk** (`rag-mvp`'s `db/seeds.rb`). With one chunk per document, this eval is really testing "pick the right *document* out of three very different topics," which semantic search handles easily. It is not yet testing "find the right *passage* within a longer document that covers multiple sub-topics," which is the harder, more realistic case where numeric-lookup weakness would actually show up.

Honest takeaway: this harness and methodology are real and working, but the current dataset is too coarse-grained to have found a genuine failure mode yet. The natural next iteration is longer seed documents (enough content per document to produce multiple chunks), so retrieval has to discriminate *within* a topic, not just between three obviously different ones.
