from dataclasses import dataclass

@dataclass
class Page:
    page_number: int
    text: str
    source: str
    
    
@dataclass
class Chunk:
    id: str
    text: str
    page_number: int
    source: str
    
    
@dataclass
class RetrievedChunk:
    text: str
    page_number: int
    source: str
    similarity_score: float
