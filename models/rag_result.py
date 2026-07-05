"""
Represents the final RAG response.
"""

from dataclasses import dataclass

from models.search_result import SearchResult


@dataclass
class RAGResult:

    answer: str

    citations: list[SearchResult]
    