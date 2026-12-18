import argparse
from functools import lru_cache

from sentence_transformers import CrossEncoder

from app.hybrid_retrieve import hybrid_retrieve_chunks

RERANKER_MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

DEFAULT_TOP_K = 5
DEFAULT_CANDIDATE_K = 20


@lru_cache(maxsize=1)
def load_reranker():
    """
    Load the Cross-Encoder model once and reuse it.
    """
    print(f"Loading reranker model: {RERANKER_MODEL_NAME}")

    return CrossEncoder(RERANKER_MODEL_NAME)


def rerank_chunks(
    question: str,
    candidate_chunks: list[dict],
    top_k: int = DEFAULT_TOP_K,
) -> list[dict]:
    """
    Reorder retrieved chunks using Cross-Encoder relevance scores.

    Each question and chunk text is passed together to the model.
    Higher scores indicate greater relevance.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    if not candidate_chunks:
        return []

    model = load_reranker()

    # Create question-document pairs.
    pairs = [(question.strip(), chunk["text"]) for chunk in candidate_chunks]

    # Calculate Cross-Encoder relevance scores.
    scores = model.predict(
        pairs,
        show_progress_bar=False,
    )

    # Attach reranking scores to the retrieved chunks.
    reranked_chunks = []

    for chunk, score in zip(candidate_chunks, scores, strict=False):
        reranked_chunks.append(
            {
                **chunk,
                "rrf_score": chunk.get(
                    "rrf_score",
                    chunk.get("score"),
                ),
                "rerank_score": float(score),
            }
        )

    # Sort by Cross-Encoder score in descending order.
    reranked_chunks.sort(
        key=lambda chunk: chunk["rerank_score"],
        reverse=True,
    )

    # Return the best top_k chunks.
    results = []

    for chunk in reranked_chunks[:top_k]:
        results.append(
            {
                **chunk,
                "score": round(chunk["rerank_score"], 4),
            }
        )

    return results


def hybrid_rerank_retrieve(
    question: str,
    top_k: int = DEFAULT_TOP_K,
    candidate_k: int = DEFAULT_CANDIDATE_K,
) -> list[dict]:
    """
    Retrieve candidates using Hybrid Search and rerank them
    using the Cross-Encoder model.
    """

    if candidate_k < 1:
        raise ValueError("candidate_k must be at least 1.")

    if top_k > candidate_k:
        raise ValueError("top_k cannot be greater than candidate_k.")

    # Step 1: Retrieve candidate chunks using Hybrid Search.
    candidate_chunks = hybrid_retrieve_chunks(
        question=question,
        top_k=candidate_k,
        candidate_k=candidate_k,
    )

    # Step 2: Rerank the candidates using Cross-Encoder.
    reranked_chunks = rerank_chunks(
        question=question,
        candidate_chunks=candidate_chunks,
        top_k=top_k,
    )

    return reranked_chunks


def main():
    parser = argparse.ArgumentParser(
        description="Retrieve and rerank FastAPI documentation chunks."
    )

    parser.add_argument(
        "--question",
        required=True,
        help="Question to search for.",
    )

    parser.add_argument(
        "--top-k",
        type=int,
        default=DEFAULT_TOP_K,
        help="Number of final chunks to return.",
    )

    parser.add_argument(
        "--candidate-k",
        type=int,
        default=DEFAULT_CANDIDATE_K,
        help="Number of Hybrid Search candidates to rerank.",
    )

    args = parser.parse_args()

    if args.top_k < 1:
        parser.error("--top-k must be at least 1")

    if args.candidate_k < 1:
        parser.error("--candidate-k must be at least 1")

    if args.top_k > args.candidate_k:
        parser.error("--top-k cannot exceed --candidate-k")

    results = hybrid_rerank_retrieve(
        question=args.question,
        top_k=args.top_k,
        candidate_k=args.candidate_k,
    )

    print("\nQuestion:", args.question)
    print(f"Candidate chunks: {args.candidate_k}")
    print(f"Final retrieved chunks: {len(results)}")

    for rank, chunk in enumerate(results, start=1):
        print("\n" + "=" * 70)
        print(f"Rank: {rank}")
        print(f"Chunk ID: {chunk['id']}")
        print(f"Source: {chunk['source']}")
        print(f"RRF score: {chunk['rrf_score']}")
        print(f"Cross-Encoder score: {chunk['rerank_score']:.4f}")
        print(f"\nText:\n{chunk['text']}")


if __name__ == "__main__":
    main()
