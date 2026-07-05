"""
Represents one retrieved chunk from ChromaDB.
"""

from dataclasses import dataclass


@dataclass
class SearchResult:
    """
    One retrieved document chunk.
    """

    id: str

    text: str

    page_number: int

    source: str

    distance: float