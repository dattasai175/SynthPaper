"""
Gap Analyst Agent for identifying research gaps.
"""
from crewai import Agent
from agents.idea_generator import get_llm
from tools.novelty_scorer import score_idea_novelty
from utils.prompts import GAP_ANALYSIS_PROMPT
from typing import List, Dict


def create_gap_analyst_agent(llm=None):
    """
    Create a gap analyst agent.
    
    Args:
        llm: Language model instance (optional)
    
    Returns:
        CrewAI Agent
    """
    if llm is None:
        llm = get_llm()
    
    return Agent(
        role="Research Gap Analyst",
        goal="Identify open research gaps and opportunities in the literature",
        backstory="""You are a research analyst who specializes in identifying gaps in existing 
        literature. You use advanced techniques like novelty scoring to find unexplored research 
        directions. You have a keen eye for spotting opportunities that others miss.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=2,
        max_execution_time=180,
    )


def identify_research_gaps(
    domain: str,
    idea: str,
    literature_summaries: List[Dict],
) -> Dict:
    """
    Identify research gaps.
    
    Args:
        domain: Research domain
        idea: Research idea
        literature_summaries: List of paper summaries
    
    Returns:
        Dictionary with identified gaps
    """
    # Score novelty
    paper_summaries = [s.get("summary", "") for s in literature_summaries]
    novelty_result = score_idea_novelty(idea, paper_summaries, top_n=5)
    
    # Format summaries for gap analysis
    summaries_text = "\n\n".join([
        f"Paper: {s.get('title', 'Unknown')}\nSummary: {s.get('summary', '')}"
        for s in literature_summaries[:10]
    ])
    
    gap_prompt = GAP_ANALYSIS_PROMPT.format(
        domain=domain,
        idea=idea,
        summaries=summaries_text,
    )
    
    # In a real implementation, this would call the LLM
    # For now, return a structured gap
    gaps = [
        {
            "gap": f"Limited research on {idea} in {domain}",
            "research_question": f"How can {idea} be effectively implemented in {domain}?",
            "importance": "Addresses a critical gap in current understanding",
            "novelty_score": novelty_result.get("novelty_score", 0.5),
        }
    ]
    
    return {
        "gaps": gaps,
        "selected_gap": gaps[0],
        "novelty_score": novelty_result.get("novelty_score", 0.5),
        "novelty_justification": novelty_result.get("justification", ""),
    }



