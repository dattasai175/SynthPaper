"""
Idea Generator Agent for generating research ideas.
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEndpoint
import os
from utils.prompts import IDEA_GENERATION_PROMPT


def create_idea_generator_agent(llm=None):
    """
    Create an idea generator agent.
    
    Args:
        llm: Language model instance (optional)
    
    Returns:
        CrewAI Agent
    """
    if llm is None:
        llm = get_llm()
    
    return Agent(
        role="Research Idea Generator",
        goal="Generate 5-10 novel, specific, and actionable research ideas for the given domain",
        backstory="""You are an expert research strategist with deep knowledge across multiple 
        scientific domains. You excel at identifying novel research directions that are both 
        scientifically rigorous and practically impactful. You have a track record of generating 
        ideas that lead to breakthrough discoveries.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=2,
        max_execution_time=120,
    )


def get_llm():
    """
    Get LLM instance based on configuration.
    Primary: Together AI (free $25 credits, no CC required)
    Fallback: Hugging Face Inference API (free tier)
    """
    # Primary: Together AI - free $25 credits on sign-up, no CC required
    together_key = os.getenv("TOGETHER_API_KEY")
    if together_key:
        try:
            return ChatOpenAI(
                model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
                api_key=together_key,
                base_url="https://api.together.xyz/v1",
                temperature=0.7,
                max_tokens=4000,
            )
        except Exception:
            pass
    
    # Fallback: Hugging Face Inference API (free tier)
    hf_token = os.getenv("HUGGINGFACE_API_KEY")
    if hf_token:
        try:
            # Try Llama 3.1 70B first
            return HuggingFaceEndpoint(
                repo_id="meta-llama/Meta-Llama-3.1-70B-Instruct",
                huggingfacehub_api_token=hf_token,
                temperature=0.7,
                max_length=4000,
            )
        except Exception:
            try:
                # Fallback to Mistral-7B-Instruct (smaller, more available)
                return HuggingFaceEndpoint(
                    repo_id="mistralai/Mistral-7B-Instruct-v0.2",
                    huggingfacehub_api_token=hf_token,
                    temperature=0.7,
                    max_length=4000,
                )
            except Exception:
                pass
    
    # Default fallback
    raise ValueError(
        "No LLM API key found. Please set TOGETHER_API_KEY (recommended, free $25 credits) "
        "or HUGGINGFACE_API_KEY (free tier). Get Together AI key at: https://api.together.xyz"
    )
