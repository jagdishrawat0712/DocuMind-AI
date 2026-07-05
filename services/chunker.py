"""
chunker.py

Convert extracted document pages into fixed-size overlapping chunks.
"""

from typing import List

from config.settings import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)

from models.page import Page
from models.chunk import Chunk


def create_chunks(pages: List[Page]) -> List[Chunk]:
    """
    Split document pages into overlapping word-based chunks.

    Args:
        pages:
            List of Page objects.

    Returns:
        List of Chunk objects.
    """

    chunks: List[Chunk] = []

    for page in pages:

        # Normalize whitespace
        text = " ".join(page.text.split())

        if not text:
            continue

        words = text.split()

        chunk_number = 1

        # Move through the page using an overlapping window
        step = CHUNK_SIZE - CHUNK_OVERLAP

        for start in range(0, len(words), step):

            end = start + CHUNK_SIZE

            chunk_words = words[start:end]

            if not chunk_words:
                continue

            chunk_text = " ".join(chunk_words)

            chunk_id = (
                f"{page.source}"
                f"_p{page.page_number}"
                f"_chunk{chunk_number}"
            )

            chunks.append(
                Chunk(
                    id=chunk_id,
                    text=chunk_text,
                    page_number=page.page_number,
                    source=page.source,
                )
            )

            chunk_number += 1

    return chunks