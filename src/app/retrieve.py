import argparse
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CHROMA_DB_DIR = PROJECT_ROOT / "chroma_db"

COLLECTION_NAME = "fastapi_docs"
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_TOP_K = 5


def load_embedding_model():
    """Load the same embedding model used during indexing."""
    return SentenceTransformer(EMBEDDING_MODEL_NAME)


def get_collection():
    """Connect to the persistent ChromaDB collection."""
    client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))

    try:
        collection = client.get_collection(COLLECTION_NAME)
    except Exception as exc:
        raise RuntimeError(
            f"ChromaDB collection '{COLLECTION_NAME}' was not found. Run the indexing step first."
        ) from exc

    stored_model = (collection.metadata or {}).get("embedding_model")

    if stored_model != EMBEDDING_MODEL_NAME:
        raise ValueError(
            f"Embedding model mismatch. Index uses '{stored_model}', "
            f"but retrieval expects '{EMBEDDING_MODEL_NAME}'."
        )

    return collection


def retrieve_chunks(question: str, top_k: int = DEFAULT_TOP_K):
    """
    Embed the question and retrieve the most relevant chunks.

    Returns a list of chunks with their source and similarity score.
    """
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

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
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    retrieved_chunks = []

    for i, chunk_id in enumerate(results["ids"][0]):
        metadata = results["metadatas"][0][i] or {}
        distance = results["distances"][0][i]

        retrieved_chunks.append(
            {
                "id": chunk_id,
                "text": results["documents"][0][i],
                "source": metadata.get("source"),
                "position": metadata.get("position"),
                "word_count": metadata.get("word_count"),
                "score": round(1 - distance, 4),
            }
        )

    return retrieved_chunks


def main():
    parser = argparse.ArgumentParser(
        description="Retrieve relevant chunks from the FastAPI documentation."
    )
    parser.add_argument(
        "--question",
        required=True,
        help="Question to search for in the documentation.",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=DEFAULT_TOP_K,
        help="Number of chunks to retrieve (default: 5).",
    )

    args = parser.parse_args()

    chunks = retrieve_chunks(args.question, args.top_k)

    print(f"\nQuestion: {args.question}")
    print(f"Retrieved chunks: {len(chunks)}")

    for rank, chunk in enumerate(chunks, start=1):
        print("\n" + "=" * 70)
        print(f"Rank: {rank}")
        print(f"Chunk ID: {chunk['id']}")
        print(f"Source: {chunk['source']}")
        print(f"Position: {chunk['position']}")
        print(f"Similarity score: {chunk['score']}")
        print(f"\nText:\n{chunk['text']}")


if __name__ == "__main__":
    main()
