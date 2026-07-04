from pathlib import Path
import fitz
from models.page import Page
from typing import List


def load_pdf(file_path: Path) -> List[Page]:
    """
    
    Load a PDF document and return a list of Page objects.
    
    Args:
    file_path: Path of PDF document
    
    Returns:
    List of Page objects containing extracted text and metadata
    
    """
    
    pages = []
    
    document = fitz.open(file_path)
    
    for page_number, page in enumerate(document,start=1):
        text = page.get_text()
        
        pages.append(
            Page(
                page_number=page_number,
                text = text,
                source = file_path.name,
            )
        )
        
    document.close()
    
    return pages
    