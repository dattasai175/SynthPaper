"""
Supervisor Agent for orchestrating the research process.
"""
from crewai import Agent
from agents.idea_generator import get_llm
from utils.prompts import SUPERVISOR_PROMPT
from typing import Dict


def create_supervisor_agent(llm=None):
    """
    Create a supervisor agent.
    
    Args:
        llm: Language model instance (optional)
    
    Returns:
        CrewAI Agent
    """
    if llm is None:
        llm = get_llm()
    
    return Agent(
        role="Research Supervisor",
        goal="Orchestrate the entire research process and ensure quality at each step",
        backstory="""You are a senior research director who oversees complex research projects. 
        You coordinate multiple specialists, ensure quality standards, and make strategic decisions 
        about research direction. You have decades of experience managing research teams and 
        delivering high-impact results.""",
        verbose=True,
        allow_delegation=True,
        llm=llm,
        max_iter=5,
        max_execution_time=600,
    )



