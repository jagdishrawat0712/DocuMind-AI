from dataclasses import dataclass



@dataclass
class Chunk:
    id: str
    text: str
    page_number: int
    source: str
    
    