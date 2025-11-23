"""
PDF downloader for research papers.
"""
import os
import httpx
from pathlib import Path
from typing import Optional
from tenacity import retry, stop_after_attempt, wait_exponential
import arxiv


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def download_pdf_from_url(url: str, output_path: str) -> Optional[str]:
    """
    Download PDF from URL.
    
    Args:
        url: URL to PDF
        output_path: Path to save PDF
    
    Returns:
        Path to downloaded PDF or None if failed
    """
    try:
        # Create output directory
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Download PDF
        with httpx.stream("GET", url, timeout=30, follow_redirects=True) as response:
            response.raise_for_status()
            with open(output_path, "wb") as f:
                for chunk in response.iter_bytes():
                    f.write(chunk)
        
        return output_path
    except Exception as e:
        print(f"Error downloading PDF from {url}: {e}")
        return None


def download_arxiv_pdf(arxiv_id: str, output_dir: str = "downloads") -> Optional[str]:
    """
    Download PDF from arXiv.
    
    Args:
        arxiv_id: arXiv paper ID (e.g., "2301.12345" or "2301.12345v1")
        output_dir: Directory to save PDF
    
    Returns:
        Path to downloaded PDF or None if failed
    """
    try:
        # Clean arXiv ID
        arxiv_id = arxiv_id.replace("arxiv:", "").replace("http://arxiv.org/abs/", "")
        
        # Get paper
        paper = next(arxiv.Search(id_list=[arxiv_id]).results())
        
        # Download PDF
        output_path = os.path.join(output_dir, f"{arxiv_id}.pdf")
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        paper.download_pdf(dirpath=output_dir, filename=f"{arxiv_id}.pdf")
        
        return output_path
    except Exception as e:
        print(f"Error downloading arXiv PDF {arxiv_id}: {e}")
        return None


def download_paper_pdf(paper: dict, output_dir: str = "downloads") -> Optional[str]:
    """
    Download PDF for a paper.
    
    Args:
        paper: Paper dictionary with url, source, etc.
        output_dir: Directory to save PDF
    
    Returns:
        Path to downloaded PDF or None if failed
    """
    url = paper.get("url", "")
    source = paper.get("source", "")
    title = paper.get("title", "unknown")
    
    # Generate filename
    safe_title = "".join(c for c in title if c.isalnum() or c in (" ", "-", "_")).rstrip()
    safe_title = safe_title[:50]  # Limit length
    filename = f"{safe_title}.pdf"
    output_path = os.path.join(output_dir, filename)
    
    # Download based on source
    if source == "arxiv":
        # Extract arXiv ID from URL
        arxiv_id = url.split("/")[-1] if "/" in url else url
        return download_arxiv_pdf(arxiv_id, output_dir)
    elif url.endswith(".pdf"):
        return download_pdf_from_url(url, output_path)
    else:
        # Try to find PDF link
        # For now, return None if not directly downloadable
        return None



