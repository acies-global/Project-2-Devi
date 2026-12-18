import argparse
import json
import logging
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHUNKS_FILE = PROJECT_ROOT / "chunks.json"
CHROMA_DB_DIR = PROJECT_ROOT / "chroma_db"

COLLECTION_NAME = "fastapi_docs"
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

BATCH_SIZE = 128

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
)

logger = logging.getLogger(__name__)


def load_chunks(chunks_file: Path) -> list[dict]:
    """Load document chunks from the JSON file."""

    if not chunks_file.exists():
        raise FileNotFoundError(f"Chunks file not found: {chunks_file}")

    with chunks_file.open("r", encoding="utf-8") as file:
        chunks = json.load(file)

    if not isinstance(chunks, list) or not chunks:
        raise ValueError("chunks.json must contain a non-empty list.")

    required_fields = {"id", "source", "position", "text"}

    for index, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            raise ValueError(f"Chunk at position {index} is not an object.")

        missing_fields = required_fields - chunk.keys()

        if missing_fields:
            raise ValueError(f"Chunk at position {index} is missing: {missing_fields}")

        if not isinstance(chunk["text"], str) or not chunk["text"].strip():
            raise ValueError(f"Chunk {chunk['id']} has empty text.")

    chunk_ids = [chunk["id"] for chunk in chunks]

    if len(chunk_ids) != len(set(chunk_ids)):
        raise ValueError("Duplicate chunk IDs found in chunks.json.")

    return chunks


def create_embeddings(
    chunks: list[dict],
    model: SentenceTransformer,
) -> list[list[float]]:
    """Convert document chunks into embedding vectors."""

    texts = [chunk["text"] for chunk in chunks]

    logger.info("Generating embeddings for %s chunks...", len(texts))

    embeddings = model.encode(
        texts,
        batch_size=BATCH_SIZE,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )

    return embeddings.tolist()


def create_index(
    chunks_file: Path = CHUNKS_FILE,
    db_directory: Path = CHROMA_DB_DIR,
    rebuild: bool = False,
) -> None:
    """Generate embeddings and persist them in ChromaDB."""

    chunks = load_chunks(chunks_file)

    logger.info("Loaded %s chunks.", len(chunks))

    # Load the embedding model.
    logger.info("Loading embedding model: %s", EMBEDDING_MODEL_NAME)

    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    # Connect to persistent ChromaDB storage.
    db_directory.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(path=str(db_directory))

    # Check whether an existing collection can be reused.
    existing_collection = None

    try:
        existing_collection = client.get_collection(name=COLLECTION_NAME)
    except Exception:
        existing_collection = None

    if existing_collection is not None:
        existing_count = existing_collection.count()
        existing_metadata = existing_collection.metadata or {}

        same_model = existing_metadata.get("embedding_model") == EMBEDDING_MODEL_NAME

        if not rebuild and same_model and existing_count == len(chunks):
            logger.info(
                "Index already exists with %s chunks. Skipping indexing.",
                existing_count,
            )
            return

        logger.info("Existing index needs to be rebuilt.")

        client.delete_collection(name=COLLECTION_NAME)

    # Create a new collection.
    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={
            "embedding_model": EMBEDDING_MODEL_NAME,
            "embedding_dimension": 384,
            "hnsw:space": "cosine",
        },
    )

    # Generate vectors.
    embeddings = create_embeddings(chunks, model)

    # Store vectors, original text and metadata in batches.
    logger.info("Storing embeddings in ChromaDB...")

    for start in range(0, len(chunks), BATCH_SIZE):
        end = start + BATCH_SIZE

        batch_chunks = chunks[start:end]
        batch_embeddings = embeddings[start:end]

        collection.add(
            ids=[chunk["id"] for chunk in batch_chunks],
            documents=[chunk["text"] for chunk in batch_chunks],
            embeddings=batch_embeddings,
            metadatas=[
                {
                    "source": chunk["source"],
                    "position": int(chunk["position"]),
                    "word_count": int(chunk.get("word_count", 0)),
                }
                for chunk in batch_chunks
            ],
        )

        logger.info(
            "Indexed %s / %s chunks.",
            min(end, len(chunks)),
            len(chunks),
        )

    logger.info("Indexing completed successfully.")
    logger.info("Total indexed chunks: %s", collection.count())
    logger.info("Database directory: %s", db_directory)
    logger.info("Collection name: %s", COLLECTION_NAME)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate and store document embeddings.")

    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Delete and recreate the existing vector index.",
    )

    args = parser.parse_args()

    create_index(rebuild=args.rebuild)


if __name__ == "__main__":
    main()
