"""
Evaluation utilities for research quality assessment.
"""
from rouge_score import rouge_scorer
from typing import List, Dict
import re


def calculate_novelty_score(
    idea: str,
    paper_summaries: List[str],
    top_n: int = 5,
) -> float:
    """
    Calculate novelty score using ROUGE-L.
    
    Args:
        idea: Research idea to evaluate
        paper_summaries: List of paper summaries
        top_n: Number of top papers to compare against
    
    Returns:
        Novelty score (0-1, higher is more novel)
    """
    if not paper_summaries:
        return 1.0  # No papers = completely novel
    
    scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)
    
    # Compare idea against top papers
    scores = []
    for summary in paper_summaries[:top_n]:
        scores.append(scorer.score(summary, idea)["rougeL"].fmeasure)
    
    # Novelty is inverse of similarity
    # Average similarity to existing work
    avg_similarity = sum(scores) / len(scores) if scores else 0.0
    
    # Novelty = 1 - similarity (with some scaling)
    novelty = 1.0 - (avg_similarity * 0.8)  # Scale to ensure some novelty
    
    return max(0.0, min(1.0, novelty))


def extract_idea_from_text(text: str) -> List[Dict[str, str]]:
    """
    Extract structured ideas from text.
    
    Args:
        text: Text containing research ideas
    
    Returns:
        List of idea dictionaries with title, description, novelty
    """
    ideas = []
    
    # Pattern to match numbered ideas
    pattern = r"(\d+)\.\s*(?:Title:\s*)?([^\n]+)\n(?:Description:\s*)?([^\n]+(?:\n[^\d]+)?)"
    
    matches = re.finditer(pattern, text, re.MULTILINE)
    
    for match in matches:
        idea_num = match.group(1)
        title = match.group(2).strip()
        description = match.group(3).strip() if match.group(3) else ""
        
        # Try to extract novelty if present
        novelty_match = re.search(r"Novelty:\s*([^\n]+)", description)
        novelty = novelty_match.group(1).strip() if novelty_match else ""
        
        ideas.append({
            "index": int(idea_num) - 1,
            "title": title,
            "description": description,
            "novelty": novelty,
        })
    
    # Fallback: split by lines if pattern doesn't match
    if not ideas:
        lines = text.split("\n")
        current_idea = None
        for line in lines:
            if re.match(r"^\d+\.", line):
                if current_idea:
                    ideas.append(current_idea)
                current_idea = {
                    "index": len(ideas),
                    "title": line.strip(),
                    "description": "",
                    "novelty": "",
                }
            elif current_idea:
                if "description" in line.lower() or not current_idea["description"]:
                    current_idea["description"] += line + "\n"
        
        if current_idea:
            ideas.append(current_idea)
    
    return ideas


def evaluate_paper_quality(paper: str) -> Dict[str, float]:
    """
    Evaluate the quality of a generated paper.
    
    Args:
        paper: Generated paper text
    
    Returns:
        Dictionary with quality metrics
    """
    metrics = {
        "word_count": len(paper.split()),
        "has_abstract": "abstract" in paper.lower()[:500],
        "has_introduction": "introduction" in paper.lower(),
        "has_method": "method" in paper.lower() or "methodology" in paper.lower(),
        "has_results": "results" in paper.lower(),
        "has_conclusion": "conclusion" in paper.lower(),
    }
    
    # Calculate completeness score
    required_sections = ["has_abstract", "has_introduction", "has_method", "has_results", "has_conclusion"]
    completeness = sum(metrics[section] for section in required_sections) / len(required_sections)
    
    metrics["completeness"] = completeness
    metrics["quality_score"] = (
        completeness * 0.6 +
        (1.0 if 1000 <= metrics["word_count"] <= 1500 else 0.5) * 0.4
    )
    
    return metrics



