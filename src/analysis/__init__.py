"""Analysis stage - analyze startups using Claude."""
import json
from typing import Optional
from anthropic import Anthropic
from src.models import (
    Startup, AnalysisResult, TeamAnalysis, ProductAnalysis,
    MarketAnalysis, RiskAnalysis
)
from src.config import settings
from src.logger import setup_logger, log_process_step

logger = setup_logger(__name__)
client = Anthropic()


def analyze_startup(startup: Startup, thesis: str) -> Optional[AnalysisResult]:
    """
    Analyze a startup using Claude.
    
    Args:
        startup: Startup to analyze
        thesis: Investment thesis to evaluate against
    
    Returns:
        AnalysisResult with complete analysis, or None if analysis fails
    """
    log_process_step("analysis", "startup_analysis_started", {
        "startup_name": startup.name,
        "website": startup.website
    })
    
    prompt = f"""You are an investment analyst at a VC firm. Analyze this startup systematically.

STARTUP INFORMATION:
- Name: {startup.name}
- Website: {startup.website or "Not provided"}
- Description: {startup.description}
- Founders: {', '.join(startup.founders) if startup.founders else "Unknown"}
- Team Signal: {startup.team_signal or "Unknown"}
- Freshness/Traction Signal: {startup.freshness_signal or "Unknown"}
- Source: {startup.source}

OUR THESIS:
{thesis}

Analyze this startup in JSON format with these exact fields:
{{
  "team": {{
    "founder_backgrounds": "Brief backgrounds of founders (2-3 sentences)",
    "prior_exits": "Any prior exits or relevant experience (or null)",
    "technical_depth": "Assessment of technical capability (or null)"
  }},
  "product": {{
    "what_they_do": "Plain language description of what product does (1-2 sentences)",
    "key_features": ["Feature 1", "Feature 2", "Feature 3"],
    "stage": "Stage: Idea / MVP / Early traction / Growth / etc"
  }},
  "market": {{
    "market_size_hint": "Rough TAM estimate or market category",
    "competitive_landscape": "Who are competitors or alternatives?",
    "why_now": "Why is this the right time for this startup?"
  }},
  "risks": {{
    "key_risks": ["Risk 1", "Risk 2", "Risk 3"],
    "open_questions": ["Question 1", "Question 2"]
  }},
  "score": <0-100 integer>,
  "score_rationale": "Why this score given our thesis (2-3 sentences)",
  "thesis_alignment": "How well does this fit our thesis? (1-2 sentences)"
}}

Be specific and grounded. If information is missing, note that directly. Don't make up team backgrounds."""

    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1500,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        response_text = message.content[0].text
        
        # Extract JSON from response
        import re
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if not json_match:
            logger.error(f"Could not parse JSON from Claude response for {startup.name}")
            return None
        
        analysis_data = json.loads(json_match.group())
        
        # Parse into AnalysisResult
        result = AnalysisResult(
            startup=startup,
            team=TeamAnalysis(**analysis_data["team"]),
            product=ProductAnalysis(**analysis_data["product"]),
            market=MarketAnalysis(**analysis_data["market"]),
            risks=RiskAnalysis(**analysis_data["risks"]),
            score=analysis_data["score"],
            score_rationale=analysis_data["score_rationale"],
            thesis_alignment=analysis_data["thesis_alignment"]
        )
        
        log_process_step("analysis", "startup_analysis_completed", {
            "startup_name": startup.name,
            "score": result.score,
            "call": "Pass" if result.score < 40 else "Watch" if result.score < 70 else "Take meeting"
        })
        
        return result
        
    except json.JSONDecodeError as e:
        logger.error(f"JSON parse error for {startup.name}: {e}")
        return None
    except Exception as e:
        logger.error(f"Error analyzing {startup.name}: {e}")
        return None


def batch_analyze(startups: list, thesis: str) -> list:
    """Analyze multiple startups."""
    results = []
    for i, startup in enumerate(startups):
        logger.info(f"Analyzing {i+1}/{len(startups)}: {startup.name}")
        result = analyze_startup(startup, thesis)
        if result:
            results.append(result)
    
    log_process_step("analysis", "batch_analysis_completed", {
        "total_analyzed": len(startups),
        "successful": len(results)
    })
    
    return results
