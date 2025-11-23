"""
FastAPI routes for the research agent.
"""
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import uuid
from datetime import datetime

from crew import ResearchCrew
import os

router = APIRouter()

# In-memory storage for research sessions (use Redis in production)
research_sessions: Dict[str, Dict[str, Any]] = {}


class ResearchRequest(BaseModel):
    """Request model for starting a research task."""
    domain: str = Field(..., description="Research domain (e.g., 'sustainable aviation fuel')")
    idea_index: Optional[int] = Field(None, description="Index of idea to pursue (0-based). If None, auto-selects best.")
    max_papers: Optional[int] = Field(20, description="Maximum number of papers to review")
    min_papers: Optional[int] = Field(15, description="Minimum number of papers to review")


class ResearchResponse(BaseModel):
    """Response model for research task."""
    session_id: str
    status: str
    message: str


class SessionStatus(BaseModel):
    """Status model for research session."""
    session_id: str
    status: str
    current_step: str
    progress: float
    results: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    created_at: str
    updated_at: str


@router.post("/research/start", response_model=ResearchResponse)
async def start_research(request: ResearchRequest, background_tasks: BackgroundTasks):
    """
    Start a new research task.
    """
    session_id = str(uuid.uuid4())
    
    # Initialize session
    research_sessions[session_id] = {
        "session_id": session_id,
        "status": "initializing",
        "current_step": "Starting research...",
        "progress": 0.0,
        "results": None,
        "error": None,
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat(),
        "domain": request.domain,
        "idea_index": request.idea_index,
        "max_papers": request.max_papers,
        "min_papers": request.min_papers,
    }
    
    # Start research in background
    background_tasks.add_task(
        run_research,
        session_id,
        request.domain,
        request.idea_index,
        request.max_papers,
        request.min_papers,
    )
    
    return ResearchResponse(
        session_id=session_id,
        status="started",
        message=f"Research task started. Session ID: {session_id}",
    )


@router.get("/research/status/{session_id}", response_model=SessionStatus)
async def get_research_status(session_id: str):
    """
    Get the status of a research task.
    """
    if session_id not in research_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = research_sessions[session_id]
    return SessionStatus(**session)


@router.get("/research/results/{session_id}")
async def get_research_results(session_id: str):
    """
    Get the results of a completed research task.
    """
    if session_id not in research_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = research_sessions[session_id]
    
    if session["status"] not in ["completed", "error"]:
        raise HTTPException(
            status_code=400,
            detail=f"Research task is still {session['status']}",
        )
    
    return session["results"]


@router.delete("/research/{session_id}")
async def delete_research_session(session_id: str):
    """
    Delete a research session.
    """
    if session_id not in research_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    del research_sessions[session_id]
    return {"message": "Session deleted successfully"}


@router.get("/research/sessions")
async def list_research_sessions():
    """
    List all research sessions.
    """
    return {
        "sessions": [
            {
                "session_id": sid,
                "status": session["status"],
                "domain": session.get("domain", "unknown"),
                "created_at": session["created_at"],
            }
            for sid, session in research_sessions.items()
        ]
    }


async def run_research(
    session_id: str,
    domain: str,
    idea_index: Optional[int],
    max_papers: int,
    min_papers: int,
):
    """
    Run the research process.
    """
    try:
        # Update status
        research_sessions[session_id]["status"] = "running"
        research_sessions[session_id]["current_step"] = "Initializing crew..."
        research_sessions[session_id]["progress"] = 0.05
        research_sessions[session_id]["updated_at"] = datetime.utcnow().isoformat()
        
        # Initialize crew
        crew = ResearchCrew(
            domain=domain,
            idea_index=idea_index,
            max_papers=max_papers,
            min_papers=min_papers,
            session_id=session_id,
            update_callback=lambda step, progress, data: update_session(
                session_id, step, progress, data
            ),
        )
        
        # Run research
        results = crew.run()
        
        # Update final status
        research_sessions[session_id]["status"] = "completed"
        research_sessions[session_id]["current_step"] = "Research completed!"
        research_sessions[session_id]["progress"] = 1.0
        research_sessions[session_id]["results"] = results
        research_sessions[session_id]["updated_at"] = datetime.utcnow().isoformat()
        
    except Exception as e:
        research_sessions[session_id]["status"] = "error"
        research_sessions[session_id]["error"] = str(e)
        research_sessions[session_id]["updated_at"] = datetime.utcnow().isoformat()


def update_session(session_id: str, step: str, progress: float, data: Dict[str, Any] = None):
    """
    Update research session with progress.
    """
    if session_id in research_sessions:
        research_sessions[session_id]["current_step"] = step
        research_sessions[session_id]["progress"] = progress
        research_sessions[session_id]["updated_at"] = datetime.utcnow().isoformat()
        
        if data:
            if research_sessions[session_id]["results"] is None:
                research_sessions[session_id]["results"] = {}
            research_sessions[session_id]["results"].update(data)



