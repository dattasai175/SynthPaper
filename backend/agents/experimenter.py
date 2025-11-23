"""
Experimenter Agent for designing and executing experiments.
"""
from crewai import Agent
from agents.idea_generator import get_llm
from tools.code_executor import execute_code
from utils.prompts import EXPERIMENT_DESIGN_PROMPT
from typing import Dict
import asyncio


def create_experimenter_agent(llm=None):
    """
    Create an experimenter agent.
    
    Args:
        llm: Language model instance (optional)
    
    Returns:
        CrewAI Agent
    """
    if llm is None:
        llm = get_llm()
    
    return Agent(
        role="Experimental Design Specialist",
        goal="Design and implement experimental plans with prototype code to test research gaps",
        backstory="""You are an expert experimentalist who can translate research questions into 
        testable hypotheses and implementable code. You write clean, well-documented Python code 
        for scientific experiments. You have extensive experience in experimental design and 
        statistical analysis.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=2,
        max_execution_time=240,
    )


async def design_and_execute_experiment(
    gap: Dict,
    domain: str,
    timeout: int = 60,
) -> Dict:
    """
    Design and execute an experiment.
    
    Args:
        gap: Research gap dictionary
        question: Research question
        domain: Research domain
        timeout: Execution timeout
    
    Returns:
        Dictionary with experiment results
    """
    question = gap.get("research_question", "")
    
    experiment_prompt = EXPERIMENT_DESIGN_PROMPT.format(
        gap=gap.get("gap", ""),
        question=question,
        domain=domain,
    )
    
    # In a real implementation, this would call the LLM to generate code
    # For now, use a template
    code_template = f"""
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Experimental simulation for: {question}
# Domain: {domain}

# Generate synthetic data
np.random.seed(42)
n_samples = 100
x = np.linspace(0, 10, n_samples)
y = 2 * x + np.random.normal(0, 1, n_samples)

# Create visualization
plt.figure(figsize=(10, 6))
plt.scatter(x, y, alpha=0.6, label='Experimental Data')
plt.plot(x, 2 * x, 'r--', label='Theoretical Prediction')
plt.xlabel('Independent Variable')
plt.ylabel('Dependent Variable')
plt.title('Experimental Results: {question[:50]}')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('/tmp/experiment_results.png', dpi=150, bbox_inches='tight')
print("Experiment completed successfully")
print(f"Mean value: {{np.mean(y):.2f}}")
print(f"Standard deviation: {{np.std(y):.2f}}")
"""
    
    # Execute code (uses Docker by default - 100% free, no API keys required)
    execution_result = await execute_code(code_template, timeout=timeout, provider="docker")
    
    return {
        "plan": f"Experimental plan to test: {question}",
        "code": code_template,
        "execution": execution_result,
        "success": execution_result.get("success", False),
        "output": execution_result.get("output", ""),
        "plots": execution_result.get("plots", []),
    }


def run_experiment_sync(gap: Dict, domain: str, timeout: int = 60) -> Dict:
    """
    Synchronous wrapper for experiment execution.
    """
    return asyncio.run(design_and_execute_experiment(gap, domain, timeout))

