"""Data models for the pipeline."""
from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class Startup(BaseModel):
    """A startup candidate."""
    name: str
    website: Optional[str] = None
    description: str
    founders: Optional[List[str]] = None
    team_signal: Optional[str] = None
    freshness_signal: Optional[str] = None  # e.g., "Launched Jan 2025", "Raised $2M", "Top HN post"
    source: str  # Where it came from
    sourced_at: datetime = Field(default_factory=datetime.now)


class TeamAnalysis(BaseModel):
    """Team analysis section."""
    founder_backgrounds: str
    prior_exits: Optional[str] = None
    technical_depth: Optional[str] = None


class ProductAnalysis(BaseModel):
    """Product analysis section."""
    what_they_do: str
    key_features: List[str] = []
    stage: Optional[str] = None  # Idea, MVP, Early traction, etc.


class MarketAnalysis(BaseModel):
    """Market analysis section."""
    market_size_hint: str
    competitive_landscape: str
    why_now: str


class RiskAnalysis(BaseModel):
    """Risk and open questions section."""
    key_risks: List[str]
    open_questions: List[str]


class AnalysisResult(BaseModel):
    """Complete analysis for a startup."""
    startup: Startup
    team: TeamAnalysis
    product: ProductAnalysis
    market: MarketAnalysis
    risks: RiskAnalysis
    score: int = Field(ge=0, le=100)
    score_rationale: str
    thesis_alignment: str


class Recommendation(BaseModel):
    """Final recommendation."""
    startup_name: str
    call: str  # "Pass", "Watch", or "Take a meeting"
    rationale: str  # Why this call
    key_catalysts: List[str]  # 2-3 things that would change our mind
    analysis: Optional[AnalysisResult] = None


class PipelineRun(BaseModel):
    """Metadata for a pipeline run."""
    query: str
    timestamp: datetime = Field(default_factory=datetime.now)
    startups_found: int = 0
    analyses_completed: int = 0
    recommendations_generated: int = 0
