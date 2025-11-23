"""
Novelty scoring tool using ROUGE-L.
"""
from utils.evaluation import calculate_novelty_score
from typing import List


def score_idea_novelty(idea: str, paper_summaries: List[str], top_n: int = 5) -> dict:
    """
    Score the novelty of a research idea compared to existing literature.
    
    Args:
        idea: Research idea to score
        paper_summaries: List of paper summaries
        top_n: Number of top papers to compare against
    
    Returns:
        Dictionary with novelty score and justification
    """
    score = calculate_novelty_score(idea, paper_summaries, top_n)
    
    if score >= 0.7:
        justification = "Highly novel - significantly different from existing literature"
    elif score >= 0.5:
        justification = "Moderately novel - some overlap with existing work but unique aspects"
    elif score >= 0.3:
        justification = "Somewhat novel - builds on existing work with incremental contributions"
    else:
        justification = "Low novelty - closely related to existing literature"
    
    return {
        "novelty_score": score,
        "justification": justification,
        "interpretation": f"Score of {score:.2f} indicates {justification.lower()}",
    }



