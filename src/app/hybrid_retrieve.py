import argparse
import json
import re
from pathlib import Path

from rank_bm25 import BM25Okapi

from app.retrieve import (
    DEFAULT_TOP_K,
    get_collection,
    load_embedding_model,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CHUNKS_FILE = PROJECT_ROOT / "chunks.json"

DEFAULT_CANDIDATES = 20
RRF_K = 60


def load_chunks():
    """Load all document chunks for BM25 keyword search."""
    if not CHUNKS_FILE.exists():
        raise FileNotFoundError(f"Chunks file not found: {CHUNKS_FILE}")

    with open(CHUNKS_FILE, encoding="utf-8") as file:
        chunks = json.load(file)

    if not chunks:
        raise ValueError("No chunks found in chunks.json.")

    return chunks


def tokenize(text: str):
    """Extract lowercase words while preserving technical underscores."""
    return re.findall(r"[a-z0-9_]+", text.lower())


def build_bm25_index(chunks):
    """Build an in-memory BM25 index."""
    tokenized_corpus = [tokenize(chunk["text"]) for chunk in chunks]

    return BM25Okapi(tokenized_corpus)


def vector_search(question: str, candidate_k: int):
    """Retrieve candidates using existing ChromaDB vectors."""
    collection = get_collection()

    if collection.count() == 0:
        return []

    model = load_embedding_model()

    question_embedding = model.encode(
        question.strip(),
        convert_to_numpy=True,
        normalize_embeddings=True,
    )

    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=min(candidate_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    chunks = []

    for i, chunk_id in enumerate(results["ids"][0]):
        metadata = results["metadatas"][0][i] or {}
        distance = results["distances"][0][i]

        chunks.append(
            {
                "id": chunk_id,
                "text": results["documents"][0][i],
                "source": metadata.get("source"),
                "position": metadata.get("position"),
                "word_count": metadata.get("word_count"),
                "vector_score": round(1 - distance, 4),
            }
        )

    return chunks


def bm25_search(question: str, chunks, bm25, candidate_k: int):
    """Retrieve candidates using BM25 keyword search."""
    tokenized_question = tokenize(question)

    scores = bm25.get_scores(tokenized_question)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True,
    )

    results = []

    for index in ranked_indices[:candidate_k]:
        chunk = chunks[index]

        results.append(
            {
                "id": chunk["id"],
                "text": chunk["text"],
                "source": chunk["source"],
                "position": chunk["position"],
                "word_count": chunk["word_count"],
                "bm25_score": round(float(scores[index]), 4),
            }
        )

    return results


def reciprocal_rank_fusion(
    vector_results,
    bm25_results,
    top_k: int,
):
    """Combine vector and BM25 rankings using RRF."""
    combined = {}

    for results, search_type in [
        (vector_results, "vector"),
        (bm25_results, "bm25"),
    ]:
        for rank, chunk in enumerate(results, start=1):
            chunk_id = chunk["id"]

            if chunk_id not in combined:
                combined[chunk_id] = {
                    "id": chunk_id,
                    "text": chunk["text"],
                    "source": chunk["source"],
                    "position": chunk["position"],
                    "word_count": chunk["word_count"],
                    "rrf_score": 0.0,
                    "vector_score": None,
                    "bm25_score": None,
                }

            combined[chunk_id]["rrf_score"] += 1 / (RRF_K + rank)

            if search_type == "vector":
                combined[chunk_id]["vector_score"] = chunk["vector_score"]
            else:
                combined[chunk_id]["bm25_score"] = chunk["bm25_score"]

    ranked_chunks = sorted(
        combined.values(),
        key=lambda chunk: chunk["rrf_score"],
        reverse=True,
    )

    return [
        {
            **chunk,
            "score": round(chunk["rrf_score"], 6),
        }
        for chunk in ranked_chunks[:top_k]
    ]


def hybrid_retrieve_chunks(
    question: str,
    top_k: int = DEFAULT_TOP_K,
    candidate_k: int = DEFAULT_CANDIDATES,
):
    """Retrieve chunks using vector search + BM25 + RRF."""
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    if candidate_k < 1:
        raise ValueError("candidate_k must be at least 1.")

    chunks = load_chunks()
    bm25 = build_bm25_index(chunks)

    vector_results = vector_search(question, candidate_k)

    bm25_results = bm25_search(
        question,
        chunks,
        bm25,
        candidate_k,
    )

    return reciprocal_rank_fusion(
        vector_results,
        bm25_results,
        top_k,
    )


def main():
    parser = argparse.ArgumentParser(description="Hybrid retrieval using vector search and BM25.")

    parser.add_argument(
        "--question",
        required=True,
        help="Question to search for.",
    )

    parser.add_argument(
        "--top-k",
        type=int,
        default=DEFAULT_TOP_K,
    )

    parser.add_argument(
        "--candidate-k",
        type=int,
        default=DEFAULT_CANDIDATES,
    )

    args = parser.parse_args()

    results = hybrid_retrieve_chunks(
        args.question,
        args.top_k,
        args.candidate_k,
    )

    print(f"\nQuestion: {args.question}")
    print(f"Retrieved chunks: {len(results)}")

    for rank, chunk in enumerate(results, start=1):
        print("\n" + "=" * 70)
        print(f"Rank: {rank}")
        print(f"Chunk ID: {chunk['id']}")
        print(f"Source: {chunk['source']}")
        print(f"RRF score: {chunk['score']}")
        print(f"Vector score: {chunk['vector_score']}")
        print(f"BM25 score: {chunk['bm25_score']}")
        print(f"\nText:\n{chunk['text']}")


if __name__ == "__main__":
    main()
