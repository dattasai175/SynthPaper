"""
Main CrewAI orchestration for the research agent.
"""
from crewai import Crew, Process, Task
from agents.idea_generator import create_idea_generator_agent, get_llm
from agents.literature_reviewer import create_literature_reviewer_agent, perform_literature_review
from agents.gap_analyst import create_gap_analyst_agent, identify_research_gaps
from agents.experimenter import create_experimenter_agent, run_experiment_sync
from agents.paper_writer import create_paper_writer_agent, draft_paper
from agents.supervisor import create_supervisor_agent
from utils.evaluation import extract_idea_from_text, evaluate_paper_quality
from utils.rendering import create_full_report_markdown, markdown_to_pdf
from typing import Optional, Callable, Dict, Any
import os
import yaml
from pathlib import Path
from datetime import datetime
import json


class ResearchCrew:
    """
    Main research crew that orchestrates the entire research process.
    """
    
    def __init__(
        self,
        domain: str,
        idea_index: Optional[int] = None,
        max_papers: int = 20,
        min_papers: int = 15,
        session_id: Optional[str] = None,
        update_callback: Optional[Callable[[str, float, Dict], None]] = None,
    ):
        """
        Initialize research crew.
        
        Args:
            domain: Research domain
            idea_index: Index of idea to pursue (None for auto-select)
            max_papers: Maximum papers to review
            min_papers: Minimum papers to review
            session_id: Session ID for tracking
            update_callback: Callback for progress updates
        """
        self.domain = domain
        self.idea_index = idea_index
        self.max_papers = max_papers
        self.min_papers = min_papers
        self.session_id = session_id
        self.update_callback = update_callback
        
        # Load config
        config_path = Path(__file__).parent / "config.yaml"
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        # Initialize LLM
        self.llm = get_llm()
        
        # Create agents
        self.idea_generator = create_idea_generator_agent(self.llm)
        self.literature_reviewer = create_literature_reviewer_agent(self.llm)
        self.gap_analyst = create_gap_analyst_agent(self.llm)
        self.experimenter = create_experimenter_agent(self.llm)
        self.paper_writer = create_paper_writer_agent(self.llm)
        self.supervisor = create_supervisor_agent(self.llm)
        
        # Results storage
        self.results = {
            "domain": domain,
            "ideas": [],
            "selected_idea": None,
            "literature_review": {},
            "gaps": {},
            "experiment": {},
            "paper": "",
            "report": "",
            "artifacts": {},
        }
    
    def _update(self, step: str, progress: float, data: Dict[str, Any] = None):
        """Update progress."""
        if self.update_callback:
            self.update_callback(step, progress, data or {})
    
    def run(self) -> Dict[str, Any]:
        """
        Run the complete research process.
        
        Returns:
            Dictionary with all results
        """
        try:
            # Step 1: Generate ideas
            self._update("Generating research ideas...", 0.1)
            ideas = self._generate_ideas()
            self.results["ideas"] = ideas
            
            # Step 2: Select idea
            self._update("Selecting best research idea...", 0.2)
            selected_idea = self._select_idea(ideas)
            self.results["selected_idea"] = selected_idea
            
            # Step 3: Literature review
            self._update("Performing literature review...", 0.3)
            literature_review = perform_literature_review(
                self.domain,
                selected_idea.get("title", ""),
                self.max_papers,
                self.min_papers,
            )
            self.results["literature_review"] = literature_review
            
            # Step 4: Gap analysis
            self._update("Identifying research gaps...", 0.5)
            gaps = identify_research_gaps(
                self.domain,
                selected_idea.get("title", ""),
                literature_review.get("papers", []),
            )
            self.results["gaps"] = gaps
            
            # Step 5: Experiment
            self._update("Designing and executing experiment...", 0.7)
            experiment = run_experiment_sync(
                gaps.get("selected_gap", {}),
                self.domain,
                timeout=60,
            )
            self.results["experiment"] = experiment
            
            # Step 6: Paper writing
            self._update("Drafting research paper...", 0.85)
            paper = draft_paper(
                self.domain,
                selected_idea.get("title", ""),
                literature_review,
                gaps.get("selected_gap", {}),
                experiment,
            )
            self.results["paper"] = paper
            
            # Step 7: Generate report
            self._update("Generating final report...", 0.95)
            report = self._generate_report()
            self.results["report"] = report
            
            # Step 8: Create artifacts
            self._update("Creating artifacts...", 0.98)
            artifacts = self._create_artifacts()
            self.results["artifacts"] = artifacts
            
            self._update("Research completed!", 1.0)
            
            return self.results
            
        except Exception as e:
            self._update(f"Error: {str(e)}", 1.0, {"error": str(e)})
            raise
    
    def _generate_ideas(self) -> list:
        """Generate research ideas."""
        from utils.prompts import IDEA_GENERATION_PROMPT
        
        task = Task(
            description=IDEA_GENERATION_PROMPT.format(domain=self.domain),
            agent=self.idea_generator,
            expected_output="A list of 5-10 numbered research ideas, each with title, description, and novelty statement",
        )
        
        crew = Crew(
            agents=[self.idea_generator],
            tasks=[task],
            process=Process.sequential,
            verbose=True,
        )
        
        result = crew.kickoff()
        
        # Extract ideas from result
        ideas = extract_idea_from_text(str(result))
        
        # If extraction failed, create default ideas
        if not ideas:
            ideas = [
                {
                    "index": i,
                    "title": f"Novel approach to {self.domain} - Idea {i+1}",
                    "description": f"A research direction exploring {self.domain}",
                    "novelty": "Addresses unexplored aspects",
                }
                for i in range(5)
            ]
        
        return ideas
    
    def _select_idea(self, ideas: list) -> dict:
        """Select the best idea."""
        if self.idea_index is not None and 0 <= self.idea_index < len(ideas):
            return ideas[self.idea_index]
        
        # Auto-select first idea (in production, would use novelty scoring)
        return ideas[0] if ideas else {}
    
    def _generate_report(self) -> str:
        """Generate full Markdown report."""
        return create_full_report_markdown(
            domain=self.results["domain"],
            idea=self.results["selected_idea"].get("title", ""),
            literature_review=self.results["literature_review"],
            gap=self.results["gaps"].get("selected_gap", {}).get("gap", ""),
            experiment=self.results["experiment"],
            results={
                "summary": self.results["experiment"].get("output", ""),
                "plots": "Plots generated during experiment",
                "timestamp": datetime.utcnow().isoformat(),
            },
            paper=self.results["paper"],
        )
    
    def _create_artifacts(self) -> Dict[str, str]:
        """Create downloadable artifacts."""
        artifacts = {}
        output_dir = Path("outputs") / (self.session_id or "default")
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Markdown report
        report_path = output_dir / "report.md"
        report_path.write_text(self.results["report"])
        artifacts["markdown"] = str(report_path)
        
        # PDF report
        try:
            pdf_path = output_dir / "report.pdf"
            markdown_to_pdf(
                self.results["report"],
                str(pdf_path),
                title=f"Research Report: {self.domain}",
            )
            artifacts["pdf"] = str(pdf_path)
        except Exception as e:
            print(f"Error generating PDF: {e}")
        
        # Code archive
        if self.results["experiment"].get("code"):
            code_path = output_dir / "experiment.py"
            code_path.write_text(self.results["experiment"]["code"])
            artifacts["code"] = str(code_path)
        
        # Full bundle (JSON)
        bundle_path = output_dir / "bundle.json"
        bundle_path.write_text(json.dumps(self.results, indent=2))
        artifacts["bundle"] = str(bundle_path)
        
        return artifacts



