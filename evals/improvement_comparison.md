# RAG Retrieval Improvement Comparison

**Generated:** 2026-12-18T00:11:06+05:30

## 1. Evaluation Configuration

- Total questions: 40
- Answerable questions: 35
- Unanswerable questions: 5
- Final top K: 5
- Hybrid candidate K: 20
- Same dataset and relevance criteria for all methods.

## 2. Overall Before vs After Comparison

| Metric | Vector Search | Hybrid Search | Hybrid + Reranking |
|---|---:|---:|---:|
| Recall@5 | 60.00% | 68.57% | 80.00% |
| MRR | 0.3862 | 0.5167 | 0.6548 |
| Successful retrievals | 21 | 24 | 28 |
| Failed retrievals | 14 | 11 | 7 |
| Average latency (seconds) | 1.0773 | 1.2246 | 2.5823 |

## 3. Improvement Over Previous Stage

| Metric | Vector to Hybrid | Hybrid to Reranked |
|---|---:|---:|
| Recall@5 change | +8.57 percentage points | +11.43 percentage points |
| MRR change | +0.1305 | +0.1381 |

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

## 5. Conclusion

This evaluation compares the original Vector Search, Hybrid Search, and Hybrid Search with Cross-Encoder Reranking using the same evaluation dataset.

Hybrid Search is measured against the Vector Search baseline. Reranking is measured against Hybrid Search to isolate the effect of the second improvement.

Review the per-question results and verify evaluation evidence before treating these measurements as final.
