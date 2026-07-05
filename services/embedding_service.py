from typing import List

import ollama

from config.settings import (
    EMBEDDING_MODEL,
    EMBEDDING_BATCH_SIZE,
)


def generate_embeddings(texts: List[str]) -> List[List[float]]:
    """
    Generate embedding vectors for a list of text strings using Ollama.

    Args:
        texts: List of text strings to embed.

    Returns:
        List of embedding vectors.
    """

    if not texts:
        return []

    try:

        all_embeddings = []

        for i in range(0, len(texts), EMBEDDING_BATCH_SIZE):

            batch = texts[i:i + EMBEDDING_BATCH_SIZE]

            response = ollama.embed(
                model=EMBEDDING_MODEL,
                input=batch,
            )

            all_embeddings.extend(
                response["embeddings"]
            )

        return all_embeddings

    except Exception as error:
        raise RuntimeError(
            f"Failed to generate embeddings: {error}"
        )
        