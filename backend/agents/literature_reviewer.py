"""
Literature Reviewer Agent for performing literature reviews.
"""
from crewai import Agent
from agents.idea_generator import get_llm
from tools.search_tool import search_papers
from tools.pdf_downloader import download_paper_pdf
from tools.pdf_to_text import extract_abstract_from_pdf
from utils.prompts import LITERATURE_REVIEW_PROMPT
from typing import List, Dict


def create_literature_reviewer_agent(llm=None):
    """
    Create a literature reviewer agent.
    
    Args:
        llm: Language model instance (optional)
    
    Returns:
        CrewAI Agent
    """
    if llm is None:
        llm = get_llm()
    
    return Agent(
        role="Literature Review Specialist",
        goal="Perform comprehensive literature review by finding, downloading, and summarizing 15-20 recent papers",
        backstory="""You are a seasoned academic researcher with expertise in systematic literature 
        reviews. You know how to find the most relevant and recent papers, extract key insights, 
        and synthesize information effectively. You have published numerous review papers in 
        top-tier journals.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3,
        max_execution_time=300,
    )


def perform_literature_review(
    domain: str,
    idea: str,
    max_papers: int = 20,
    min_papers: int = 15,
) -> Dict:
    """
    Perform literature review for a research idea.
    
    Args:
        domain: Research domain
        idea: Research idea
        max_papers: Maximum number of papers
        min_papers: Minimum number of papers
    
    Returns:
        Dictionary with literature review results
    """
    # Search for papers
    query = f"{domain} {idea}"
    papers = search_papers(query, max_results=max_papers)
    
    # Summarize papers
    summaries = []
    for paper in papers[:max_papers]:
        # Try to download and extract text
        pdf_path = download_paper_pdf(paper, output_dir="downloads")
        abstract = paper.get("abstract", "")
        
        if pdf_path:
            extracted_abstract = extract_abstract_from_pdf(pdf_path)
            if extracted_abstract:
                abstract = extracted_abstract
        
        # Create summary using LLM
        summary_prompt = LITERATURE_REVIEW_PROMPT.format(
            title=paper.get("title", ""),
            authors=", ".join(paper.get("authors", [])),
            abstract=abstract[:1000],  # Limit length
            url=paper.get("url", ""),
        )
        
        # In a real implementation, this would call the LLM
        # For now, use abstract as summary
        summary = {
            "title": paper.get("title", ""),
            "authors": paper.get("authors", []),
            "summary": abstract[:300],  # Limit to 300 words
            "url": paper.get("url", ""),
            "source": paper.get("source", ""),
        }
        summaries.append(summary)
    
    return {
        "papers": summaries,
        "paper_count": len(summaries),
        "summary": f"Reviewed {len(summaries)} papers on {domain} and {idea}",
        "key_findings": "Key findings extracted from papers...",  # Would be LLM-generated
    }



