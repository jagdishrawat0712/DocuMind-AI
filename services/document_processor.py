"""
document_processor.py

Orchestrates the complete document ingestion pipeline.

Responsibilities:
- Load a document
- Create chunks
- Generate embeddings
- Store chunks in the vector database

This module does NOT:
- Read PDFs directly
- Generate embeddings itself
- Manage ChromaDB directly
"""

from pathlib import Path

from services.pdf_loader import load_pdf
from services.chunker import create_chunks
from services.embedding_service import generate_embeddings
from services.vector_store import store_chunks


def process_document(file_path: Path) -> dict:
    """
    Process a PDF document and store it in the vector database.

    Pipeline:
        PDF
          ↓
        Load Pages
          ↓
        Create Chunks
          ↓
        Generate Embeddings
          ↓
        Store in ChromaDB

    Args:
        file_path:
            Path to the PDF document.

    Returns:
        Dictionary containing processing statistics.
    """

    print("=" * 60)
    print("Loading PDF...")
    print("=" * 60)

    pages = load_pdf(file_path)

    print(f"Pages loaded : {len(pages)}")

    print("\n" + "=" * 60)
    print("Creating Chunks...")
    print("=" * 60)

    chunks = create_chunks(pages)

    print(f"Chunks created : {len(chunks)}")

    print("\n" + "=" * 60)
    print("Generating Embeddings...")
    print("=" * 60)

    texts = [
        chunk.text
        for chunk in chunks
    ]

    embeddings = generate_embeddings(texts)

    print(f"Embeddings generated : {len(embeddings)}")

    print("\n" + "=" * 60)
    print("Saving to ChromaDB...")
    print("=" * 60)

    stored = store_chunks(
        chunks,
        embeddings,
    )

    print(f"Stored {stored} chunks successfully.")

    return {
        "document": file_path.name,
        "pages": len(pages),
        "chunks": len(chunks),
        "stored": stored,
    }