"""
Prompt templates for agents.
"""

IDEA_GENERATION_PROMPT = """You are an expert research strategist. Given a research domain, generate 5-10 novel, specific, and actionable research ideas.

Domain: {domain}

Requirements:
1. Each idea must be specific and actionable (not generic)
2. Ideas should be novel and address real research gaps
3. Ideas should be feasible to test experimentally
4. Format each idea as: "Title: [idea title]\nDescription: [2-3 sentence description]\nNovelty: [why this is novel]"

Output format:
1. [Idea 1]
2. [Idea 2]
...
"""

LITERATURE_REVIEW_PROMPT = """You are a literature review specialist. Summarize the following research paper in under 300 words.

Paper Title: {title}
Authors: {authors}
Abstract: {abstract}
URL: {url}

Provide a concise summary covering:
1. Main research question/objective
2. Methodology
3. Key findings
4. Limitations or gaps mentioned

Summary:"""

GAP_ANALYSIS_PROMPT = """You are a research gap analyst. Analyze the following literature summaries and identify open research gaps.

Research Domain: {domain}
Selected Idea: {idea}

Literature Summaries:
{summaries}

Identify 3-5 specific research gaps that:
1. Are not addressed in the existing literature
2. Are directly related to the selected research idea
3. Can be tested experimentally
4. Have clear research questions

Format:
Gap 1: [gap description]
Research Question: [specific question]
Why Important: [rationale]

Gap 2: ...
"""

EXPERIMENT_DESIGN_PROMPT = """You are an experimental design specialist. Design an experiment to test the following research gap.

Research Gap: {gap}
Research Question: {question}
Domain: {domain}

Create:
1. A detailed experimental plan (hypothesis, variables, methodology)
2. Python prototype code that:
   - Implements the experiment
   - Generates synthetic or simulated data if needed
   - Creates visualizations (plots)
   - Includes clear documentation
   - Can run in a sandbox environment

Output format:
## Experimental Plan
[detailed plan]

## Python Code
```python
[complete, runnable Python code]
```
"""

PAPER_WRITING_PROMPT = """You are an academic paper writer. Write a 1000-1500 word structured research paper based on the following information.

Research Domain: {domain}
Research Idea: {idea}
Literature Review: {literature_review}
Gap Identified: {gap}
Experimental Results: {results}

Structure the paper with:
1. Abstract (150-200 words)
2. Introduction (200-300 words)
3. Related Work (250-350 words)
4. Method (200-300 words)
5. Results (200-300 words)
6. Conclusion (150-200 words)

Write in academic style, cite relevant papers, and ensure the paper is ready for arXiv submission.
"""

NOVELTY_EVALUATION_PROMPT = """Evaluate the novelty of the following research idea compared to existing literature.

Research Idea: {idea}
Top Papers:
{papers}

Provide a novelty score (0-1) and brief justification.
Score: [0.0-1.0]
Justification: [why this score]
"""

SUPERVISOR_PROMPT = """You are a research supervisor overseeing an autonomous research project.

Current Status: {status}
Domain: {domain}

Review the progress and provide guidance for the next step. Ensure quality and scientific rigor at each stage.
"""



