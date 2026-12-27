# Retrieval Approaches and Evaluation

##  Overview

This project implements a Retrieval-Augmented Generation (RAG) application over FastAPI documentation.

The application retrieves relevant documentation chunks based on a user's question and uses the retrieved content to generate a grounded answer with citations.

Three retrieval approaches were implemented and evaluated:

1. **Vector Search** – Initial baseline retrieval approach.
2. **Hybrid Search** – Combines semantic vector search with keyword-based BM25 search using Reciprocal Rank Fusion (RRF).
3. **Hybrid Search + Cross-Encoder Reranking** – Uses Hybrid Search to retrieve candidate chunks and a Cross-Encoder model to reorder them based on their relevance to the question.

The purpose of these improvements was to increase retrieval accuracy and ensure that the most relevant documentation appears near the top of the results.

###  Embedding Generation and Vector Database

Each documentation chunk is converted into a numerical representation called an embedding.

An embedding represents the semantic meaning of the text as a vector of numbers.

This project uses:

- Embedding model: `sentence-transformers/all-MiniLM-L6-v2`
- Embedding dimensions: 384
- Vector database: ChromaDB
- Distance metric: Cosine distance

The generated embeddings are stored persistently in ChromaDB along with their corresponding chunk text and metadata.

When a user submits a question:

1. The question is converted into an embedding using the same embedding model.
2. ChromaDB compares the question embedding with the stored document embeddings.
3. The most semantically similar chunks are retrieved.
4. The retrieved chunks are passed to the answer-generation component.

This allows the application to find relevant documentation even when the wording of the question differs from the wording in the original documentation.

##  Approach 1: Vector Search (Baseline)

### What is Vector Search?

Vector Search retrieves documents based on semantic similarity.

Instead of looking for exact keyword matches, it compares the meaning of the user's question with the meaning of stored documentation chunks.

For example:

User question:

"What does response_model do in FastAPI?"

The documentation may contain:

"The response_model parameter is used to define the response schema and validate, document, and serialize the output."

Even though the wording is different, vector search can identify the semantic relationship between the question and the documentation.


### Vector Search Evaluation Results

| Metric                  | Result |
|-------------------------|--------|
| Total questions         | 55     |
| Answerable questions    | 50     |
| Unanswerable questions  | 5      |
| Top K                   | 5      |
| Recall@5                | 60.00% |
| MRR                     | 0.4070 |
| Successful retrievals   | 30/50  |
| Failed retrievals       | 20     |
| Average latency         | 1.7713 seconds |
---

## Approach 2: Hybrid Search (Vector Search + BM25)

### Why Was Hybrid Search Introduced?

Vector Search focuses on semantic similarity.
However, technical documentation often contains specific terms that are important for retrieving the correct information.

For example:

"What is the purpose of response_model_exclude_unset?"

A vector search approach may retrieve chunks discussing response models generally, even if they do not contain the exact parameter.

To address this limitation, Hybrid Search combines two retrieval techniques:

1. Vector Search – Finds semantically similar content.
2. BM25 Search – Finds content based on keyword relevance.

Combining both approaches helps retrieve documentation based on meaning as well as important technical terms.

###  What is BM25?
BM25 stands for Best Matching 25.
It is a keyword-based information retrieval algorithm.
BM25 evaluates how relevant a document is to a search query by considering factors such as:

- How frequently query terms appear in a document.
- How rare those terms are across the document collection.
- The length of the document.

For example, if a question contains the term `response_model`, BM25 can prioritize documentation chunks containing that exact term.

Unlike Vector Search, BM25 does not require embeddings.

### What is Reciprocal Rank Fusion (RRF)?

RRF is a ranking technique used to combine results from multiple search systems.
Instead of directly comparing the vector similarity score with the BM25 score, RRF uses the position of each result in its respective ranked list.

The formula is:
RRF Score = Σ 1 / (k + rank)

Where:

- `k` is a constant used to reduce the impact of high-ranked positions. This project uses `k = 60`.
- `rank` is the position of a document in a retrieval result list.
- The scores from both retrieval lists are added when a document appears in both.

A document appearing near the top of both lists receives a stronger combined score.

**Example:**

Suppose a documentation chunk appears at:
- Rank 1 in Vector Search.
- Rank 3 in BM25 Search.

Its combined RRF score is:

`1 / (60 + 1) + 1 / (60 + 3)`

The RRF process ranks all combined results using their calculated scores.
Finally, the top 5 chunks are returned.


### Why Does Hybrid Search Improve Retrieval?

Hybrid Search combines the strengths of both retrieval techniques.

| Vector Search | BM25 Search |
|---|---|
| Understands semantic similarity | Matches important keywords |
| Finds related concepts | Finds exact technical terms |
| Uses embeddings | Uses tokenized text |
| Can retrieve paraphrased content | Can retrieve specific parameter names |

Combining the two approaches helps improve retrieval coverage.

### Hybrid Search Evaluation Results

| Metric                 | Vector Search | Hybrid Search |
|------------------------|---------------|---------------|
| Recall@5               | 60.00%        | 74.00%        |
| MRR                    | 0.4070        | 0.5750        |
| Successful retrievals  | 30/50         | 37/50         |
| Failed retrievals      | 20            | 13            |


## Approach 3: Hybrid Search + Cross-Encoder Reranking

### Why Was Reranking Introduced?

Hybrid Search improves the initial retrieval process by combining Vector Search and BM25.

However, RRF combines results based on their ranking positions. It does not deeply evaluate how relevant each retrieved chunk is to the original question.

For example, Hybrid Search may retrieve 20 candidate chunks, but some of them may only be partially related to the question.
The Cross-Encoder reranker provides an additional relevance-checking step.
It evaluates the question and each candidate chunk together and produces a relevance score.
The candidates are then sorted using these scores.

###  What is a Cross-Encoder?

A Cross-Encoder is a model that evaluates two pieces of text together.
In this project, the two inputs are:
1. The user's question.
2. A retrieved documentation chunk.

The model processes both inputs together and generates a relevance score.
A higher score indicates that the model considers the chunk more relevant to the question.
Unlike a bi-encoder embedding model, which separately encodes the question and document, a Cross-Encoder jointly evaluates the question-document pair.


### Reranked Search Evaluation Results

| Metric                   | Hybrid Search | Hybrid + Reranking |
|--------------------------|---------------|--------------------|
| Recall@5                 | 74.00%        | 82.00%             |
| MRR                      | 0.5750        | 0.7050             |
| Successful retrievals    | 37/50         | 41/50              |
| Failed retrievals        | 13            | 9                  |

**Improvement over Hybrid Search:**

- Recall@5 improved from 68.57% to 80.00%.
- Improvement in Recall@5: 11.43 percentage points.
- MRR improved from 0.5167 to 0.6548.
- Four additional answerable questions were successfully retrieved.

---

## Final Comparison of All Three Approaches

The following table summarizes the evaluation results across all three retrieval approaches.

| Metric                     | Vector Search | Hybrid Search | Hybrid + Reranking |
|----------------------------|---------------|---------------|--------------------|
| Total questions            | 55            | 55            | 55                 |
| Answerable questions       | 50            | 50            | 50                 |
| Unanswerable questions     | 5             | 5             | 5                  |
| Recall@5                   | 60.00%        | 74.00%        | **82.00%**         |
| MRR                        | 0.4070        | 0.5750        | **0.7050**         |
| Successful retrievals      | 30/50         | 37/50         | **41/50**          |
| Failed retrievals          | 20            | 13            | **9**              |

### Recall@5

Recall@5 measures whether the relevant documentation chunk is present anywhere in the top 5 retrieved results.

Formula:

Recall@5 = Number of answerable questions with a relevant chunk in the top 5 / Total number of answerable questions

For this project:

- Total answerable questions: 35
- Relevant chunks retrieved in the top 5 using the final approach: 28

Recall@5 = 28 / 35 = 0.80 = 80%

A higher Recall@5 means the system successfully retrieves relevant documentation for more questions.

### Mean Reciprocal Rank (MRR)

MRR measures how high the first relevant result appears in the retrieved ranking.

The reciprocal rank for each question is calculated as:

Reciprocal Rank = 1 / Rank of the first relevant result

Examples:

| Position of First Relevant Chunk | Reciprocal Rank |
|---|---:|
| Rank 1 | 1.0000 |
| Rank 2 | 0.5000 |
| Rank 3 | 0.3333 |
| Rank 4 | 0.2500 |
| Rank 5 | 0.2000 |
| Not found in top 5 | 0.0000 |

MRR is calculated by taking the average reciprocal rank across all answerable questions.

A higher MRR means relevant chunks tend to appear closer to the top of the search results.


##  Conclusion

The project started with Vector Search as the baseline retrieval approach.

Although Vector Search provides semantic retrieval, it may not always retrieve documentation containing specific technical keywords.

Hybrid Search was introduced to combine semantic retrieval with keyword-based retrieval using BM25 and Reciprocal Rank Fusion.

Cross-Encoder Reranking was then added to improve the ordering of the candidate chunks based on their relevance to the original question.

The evaluation results demonstrate the improvement at each stage:

- Vector Search: 60.00% Recall@5
- Hybrid Search: 68.57% Recall@5
- Hybrid Search + Reranking: 80.00% Recall@5

The final approach achieved an 80% Recall@5 and an MRR of 0.6548, making it the best-performing retrieval approach among the three evaluated methods.

Further work includes improving abstention for unanswerable questions, reviewing answer faithfulness, and verifying evaluation evidence labels.