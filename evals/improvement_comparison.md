# RAG Retrieval Improvement Comparison

**Generated:** 2026-12-27T08:16:44+05:30

## 1. Evaluation Configuration

- Total questions: 55
- Answerable questions: 50
- Unanswerable questions: 5
- Final top K: 5
- Hybrid candidate K: 20
- Same dataset and relevance criteria for all methods.

## 2. Overall Before vs After Comparison

| Metric | Vector Search | Hybrid Search | Hybrid + Reranking |
|---|---:|---:|---:|
| Recall@5 | 60.00% | 74.00% | 82.00% |
| MRR | 0.4070 | 0.5750 | 0.7050 |
| Successful retrievals | 30 | 37 | 41 |
| Failed retrievals | 20 | 13 | 9 |
| Average latency (seconds) | 1.7713 | 1.8957 | 3.4006 |

## 3. Improvement Over Previous Stage

| Metric | Vector to Hybrid | Hybrid to Reranked |
|---|---:|---:|
| Recall@5 change | +14.00 percentage points | +8.00 percentage points |
| MRR change | +0.1680 | +0.1300 |

## 4. Per-Question Comparison

| Question | Vector rank | Hybrid rank | Reranked rank | Vector to Hybrid | Hybrid to Reranked |
|---|---:|---:|---:|---|---|
| q01 | 4 | 4 | 1 | Unchanged | Improved |
| q02 | 1 | 1 | 1 | Unchanged | Unchanged |
| q03 | 1 | 1 | 1 | Unchanged | Unchanged |
| q04 | 2 | 1 | 1 | Improved | Unchanged |
| q05 | 3 | - | 1 | Lost | Recovered |
| q06 | 3 | 4 | 3 | Worsened | Improved |
| q07 | 2 | - | 1 | Lost | Recovered |
| q08 | 2 | 1 | 1 | Improved | Unchanged |
| q09 | 1 | 1 | 2 | Unchanged | Worsened |
| q10 | - | 1 | 1 | Recovered | Unchanged |
| q11 | - | 4 | 1 | Recovered | Improved |
| q12 | - | 2 | 1 | Recovered | Improved |
| q13 | 1 | 1 | 2 | Unchanged | Worsened |
| q14 | 5 | 1 | 1 | Improved | Unchanged |
| q15 | 5 | 4 | - | Improved | Lost |
| q16 | 2 | 1 | 1 | Improved | Unchanged |
| q17 | 1 | 1 | 1 | Unchanged | Unchanged |
| q18 | - | - | - | Not found | Not found |
| q19 | 5 | 2 | 1 | Improved | Improved |
| q20 | - | 3 | 2 | Recovered | Improved |
| q26 | 1 | 1 | 1 | Unchanged | Unchanged |
| q27 | 1 | 1 | 1 | Unchanged | Unchanged |
| q28 | 1 | 1 | 1 | Unchanged | Unchanged |
| q29 | - | 4 | 2 | Recovered | Improved |
| q30 | 2 | 2 | 2 | Unchanged | Unchanged |
| q31 | - | - | - | Not found | Not found |
| q32 | - | - | - | Not found | Not found |
| q33 | - | - | - | Not found | Not found |
| q34 | - | - | - | Not found | Not found |
| q35 | 2 | 1 | 1 | Improved | Unchanged |
| q36 | - | - | 1 | Not found | Recovered |
| q37 | - | - | - | Not found | Not found |
| q38 | 1 | - | 3 | Lost | Recovered |
| q39 | - | - | 2 | Not found | Recovered |
| q40 | - | 1 | 4 | Recovered | Worsened |
| q41 | - | 3 | 1 | Recovered | Improved |
| q42 | 1 | 1 | 1 | Unchanged | Unchanged |
| q43 | - | 2 | 3 | Recovered | Worsened |
| q44 | 1 | 1 | 1 | Unchanged | Unchanged |
| q45 | 1 | 1 | 1 | Unchanged | Unchanged |
| q46 | 2 | 1 | 1 | Improved | Unchanged |
| q47 | 2 | 1 | 1 | Improved | Unchanged |
| q48 | 2 | - | 1 | Lost | Recovered |
| q49 | - | 1 | 1 | Recovered | Unchanged |
| q50 | 1 | 1 | 1 | Unchanged | Unchanged |
| q51 | 1 | 1 | - | Unchanged | Lost |
| q52 | - | - | 1 | Not found | Recovered |
| q53 | 3 | 1 | 1 | Improved | Unchanged |
| q54 | - | 2 | 1 | Recovered | Improved |
| q55 | - | 3 | - | Recovered | Lost |

## 5. Conclusion

This evaluation compares the original Vector Search, Hybrid Search, and Hybrid Search with Cross-Encoder Reranking using the same evaluation dataset.

Hybrid Search is measured against the Vector Search baseline. Reranking is measured against Hybrid Search to isolate the effect of the second improvement.

Review the per-question results and verify evaluation evidence before treating these measurements as final.
