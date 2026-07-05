"""
vector_store.py

This module is responsible for interacting with ChromaDB.

Responsibilities
----------------
- Create/Open ChromaDB collection
- Store document chunks
- Manage vector database

This module does NOT
--------------------
- Generate embeddings
- Load PDFs
- Split text
- Call the LLM
"""

from pathlib import Path
import shutil
from typing import List

import chromadb

from config.settings import (
    CHROMA_COLLECTION,
    CHROMA_DB_PATH,
    TOP_K,
)

from models.chunk import Chunk
from models.search_result import SearchResult
from services.embedding_service import generate_embeddings


def get_collection():
    """
    Create or open the ChromaDB collection.

    Returns:
        ChromaDB Collection object.
    """

    client = chromadb.PersistentClient(
        path=CHROMA_DB_PATH
    )

    collection = client.get_or_create_collection(
        name=CHROMA_COLLECTION
    )

    return collection


def store_chunks(
    chunks: List[Chunk],
    embeddings: List[List[float]],
) -> int:
    """
    Store chunks and embeddings inside ChromaDB.

    Args:
        chunks:
            List of Chunk objects.

        embeddings:
            Embedding vector for each chunk.

    Returns:
        Number of chunks stored.

    Raises:
        ValueError:
            If the number of chunks and embeddings do not match.
    """

    if len(chunks) != len(embeddings):
        raise ValueError(
            "Chunks and embeddings count must be equal."
        )

    collection = get_collection()

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:

        ids.append(chunk.id)

        documents.append(chunk.text)

        metadatas.append(
            {
                "page_number": chunk.page_number,
                "source": chunk.source,
            }
        )

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    return len(chunks)


from models.search_result import SearchResult
from services.embedding_service import generate_embeddings
from config.settings import TOP_K


def search(
    query: str,
    top_k: int = TOP_K,
) -> list[SearchResult]:
    """
    Search ChromaDB for the most relevant chunks.

    Args:
        query: User query.
        top_k: Number of results to return.

    Returns:
        List of SearchResult objects.
    """

    collection = get_collection()

    # Generate embedding for the query
    print(f"Query: {query}")
    query_embedding = generate_embeddings([query])[0]

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=[
            "documents",
            "metadatas",
            "distances",
        ],
    )
    ids = results["ids"][0]
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    search_results = []

    for id_, document, metadata, distance in zip(
        ids,
        documents,
        metadatas,
        distances,
    ):

        search_results.append(

            SearchResult(

                id=id_,

                text=document,

                page_number=metadata["page_number"],

                source=metadata["source"],

                distance=distance,

            )

        )

    return search_results



def clear_database() -> None:
    """
    Delete the entire ChromaDB database.

    Use this only during development/testing when you want
    to rebuild the vector database from scratch.
    """

    db_path = Path(CHROMA_DB_PATH)

    if db_path.exists():
        shutil.rmtree(db_path)
        print("ChromaDB deleted successfully.")
    else:
        print("ChromaDB does not exist.")
