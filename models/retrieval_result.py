"""
Represents the output of the Retriever.
"""

from dataclasses import dataclass

from models.search_result import SearchResult


@dataclass
class RetrievalResult:
    """
    Contains both the formatted context and
    the original retrieved chunks.
    """

    query: str

    context: str

    results: list[SearchResult]