"""
PDF to text conversion using PyMuPDF.
"""
import fitz  # PyMuPDF
from pathlib import Path
from typing import Optional


def extract_text_from_pdf(pdf_path: str) -> Optional[str]:
    """
    Extract text from PDF file.
    
    Args:
        pdf_path: Path to PDF file
    
    Returns:
        Extracted text or None if failed
    """
    try:
        doc = fitz.open(pdf_path)
        text = ""
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            text += page.get_text()
        
        doc.close()
        return text
    except Exception as e:
        print(f"Error extracting text from PDF {pdf_path}: {e}")
        return None


def extract_abstract_from_pdf(pdf_path: str) -> Optional[str]:
    """
    Extract abstract from PDF (first few paragraphs).
    
    Args:
        pdf_path: Path to PDF file
    
    Returns:
        Abstract text or None if failed
    """
    try:
        text = extract_text_from_pdf(pdf_path)
        if not text:
            return None
        
        # Try to find abstract section
        text_lower = text.lower()
        abstract_start = text_lower.find("abstract")
        
        if abstract_start != -1:
            # Extract text after "abstract"
            abstract_text = text[abstract_start + 8:abstract_start + 2000]  # First 2000 chars
            # Find end of abstract (usually before "introduction" or "1.")
            intro_start = abstract_text.lower().find("introduction")
            if intro_start != -1:
                abstract_text = abstract_text[:intro_start]
            return abstract_text.strip()
        else:
            # Return first 500 words as fallback
            words = text.split()[:500]
            return " ".join(words)
    except Exception as e:
        print(f"Error extracting abstract from PDF {pdf_path}: {e}")
        return None



