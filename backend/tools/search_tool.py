"""
Search tools for finding research papers.
Uses free APIs: Brave Search (primary), arXiv, Semantic Scholar (fallbacks).
"""
import os
from typing import List, Dict, Optional
import arxiv
from semanticscholar import SemanticScholar
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential


def search_arxiv_papers(query: str, max_results: int = 10) -> List[Dict]:
    """
    Search for papers on arXiv (100% free, no API key required).
    
    Args:
        query: Search query
        max_results: Maximum number of results
    
    Returns:
        List of paper dictionaries
    """
    try:
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.SubmittedDate,
        )
        
        papers = []
        for result in search.results():
            papers.append({
                "title": result.title,
                "authors": [author.name for author in result.authors],
                "abstract": result.summary,
                "url": result.entry_id,
                "published": result.published.isoformat(),
                "source": "arxiv",
            })
        
        return papers
    except Exception as e:
        print(f"Error searching arXiv: {e}")
        return []


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def search_semantic_scholar_papers(query: str, max_results: int = 10) -> List[Dict]:
    """
    Search for papers on Semantic Scholar (100% free, no API key required).
    
    Args:
        query: Search query
        max_results: Maximum number of results
    
    Returns:
        List of paper dictionaries
    """
    try:
        # Semantic Scholar API works without key, but better rate limits with key
        sch = SemanticScholar(api_key=os.getenv("SEMANTIC_SCHOLAR_API_KEY"))
        results = sch.search_paper(query, limit=max_results)
        
        papers = []
        for paper in results:
            papers.append({
                "title": paper.title,
                "authors": [author.name for author in paper.authors] if paper.authors else [],
                "abstract": paper.abstract or "",
                "url": paper.url or "",
                "published": str(paper.year) if paper.year else "",
                "source": "semantic_scholar",
            })
        
        return papers
    except Exception as e:
        print(f"Error searching Semantic Scholar: {e}")
        return []


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def search_with_brave(query: str, max_results: int = 10) -> List[Dict]:
    """
    Search for research papers using Brave Search API.
    Free tier: 2,000 queries/month, no credit card required.
    
    Args:
        query: Search query
        max_results: Maximum number of results
    
    Returns:
        List of paper dictionaries
    """
    api_key = os.getenv("BRAVE_API_KEY")
    if not api_key:
        return []
    
    try:
        url = "https://api.search.brave.com/res/v1/web/search"
        headers = {
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "X-Subscription-Token": api_key,
        }
        params = {
            "q": f"{query} site:arxiv.org OR site:scholar.google.com OR site:semanticscholar.org",
            "count": max_results,
            "safesearch": "moderate",
        }
        
        response = httpx.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        papers = []
        for result in data.get("web", {}).get("results", [])[:max_results]:
            papers.append({
                "title": result.get("title", ""),
                "authors": [],
                "abstract": result.get("description", ""),
                "url": result.get("url", ""),
                "published": "",
                "source": "brave",
            })
        
        return papers
    except Exception as e:
        print(f"Error searching with Brave: {e}")
        return []


def search_papers(
    query: str,
    max_results: int = 20,
    sources: Optional[List[str]] = None,
) -> List[Dict]:
    """
    Search papers across multiple sources.
    Primary: Brave Search (free 2K queries/month)
    Fallbacks: arXiv, Semantic Scholar (100% free, no key)
    
    Args:
        query: Search query
        max_results: Maximum number of results
        sources: List of sources to use (brave, arxiv, semantic_scholar)
    
    Returns:
        Combined list of papers
    """
    if sources is None:
        sources = ["arxiv", "semantic_scholar"]
        # Add Brave if API key is available
        if os.getenv("BRAVE_API_KEY"):
            sources.insert(0, "brave")  # Use Brave as primary
    
    all_papers = []
    results_per_source = max_results // len(sources) + 1
    
    # Try Brave first (if available)
    if "brave" in sources and os.getenv("BRAVE_API_KEY"):
        brave_results = search_with_brave(query, results_per_source)
        if brave_results:
            all_papers.extend(brave_results)
    
    # Always use free sources
    if "arxiv" in sources:
        all_papers.extend(search_arxiv_papers(query, results_per_source))
    
    if "semantic_scholar" in sources:
        all_papers.extend(search_semantic_scholar_papers(query, results_per_source))
    
    # Remove duplicates based on title similarity
    unique_papers = []
    seen_titles = set()
    for paper in all_papers:
        title_lower = paper["title"].lower()
        if title_lower not in seen_titles:
            seen_titles.add(title_lower)
            unique_papers.append(paper)
    
    return unique_papers[:max_results]
