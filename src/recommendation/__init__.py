"""Recommendation stage - generate memos and recommendations."""
from anthropic import Anthropic
from src.models import AnalysisResult, Recommendation
from src.config import settings
from src.logger import setup_logger, log_process_step
import json
import re

logger = setup_logger(__name__)
client = Anthropic()


def generate_memo(analysis: AnalysisResult, thesis: str) -> Recommendation:
    """
    Generate a one-page memo with recommendation using Claude.
    
    Args:
        analysis: AnalysisResult from analysis stage
        thesis: Investment thesis for context
    
    Returns:
        Recommendation with memo content
    """
    log_process_step("recommendation", "memo_generation_started", {
        "startup_name": analysis.startup.name,
        "score": analysis.score
    })
    
    # Build context from analysis
    context = f"""ANALYSIS SUMMARY:
Team Score Factors: {analysis.team.founder_backgrounds}
Product: {analysis.product.what_they_do}
Market: {analysis.market.market_size_hint}
Key Risks: {', '.join(analysis.risks.key_risks[:2])}
Analysis Score: {analysis.score}/100"""

    prompt = f"""You are a VC partner writing a quick memo on whether to meet with a startup.

STARTUP: {analysis.startup.name}
WEBSITE: {analysis.startup.website or "N/A"}
CONTEXT:
{context}

OUR THESIS: {thesis}

Write a one-page memo (150-250 words) with:
1. Quick summary (what they do, why it matters)
2. The bet (what would make this big)
3. The concern (what could kill this)
4. The call: PASS / WATCH / TAKE A MEETING

End with exactly 2-3 specific things that would change your mind about this company.

Format your response as JSON:
{{
  "call": "PASS" or "WATCH" or "TAKE A MEETING",
  "memo": "The one-page memo text here...",
  "catalysts": ["Thing 1 that would change our mind", "Thing 2 that would change our mind"]
}}"""

    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=800,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        response_text = message.content[0].text
        
        # Extract JSON
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if not json_match:
            logger.error(f"Could not parse JSON from memo generation for {analysis.startup.name}")
            # Fallback recommendation
            return Recommendation(
                startup_name=analysis.startup.name,
                call="WATCH",
                rationale="Analysis complete, review memo separately",
                key_catalysts=[],
                analysis=analysis
            )
        
        memo_data = json.loads(json_match.group())
        
        recommendation = Recommendation(
            startup_name=analysis.startup.name,
            call=memo_data.get("call", "WATCH"),
            rationale=memo_data.get("memo", "See analysis"),
            key_catalysts=memo_data.get("catalysts", []),
            analysis=analysis
        )
        
        log_process_step("recommendation", "memo_generation_completed", {
            "startup_name": analysis.startup.name,
            "call": recommendation.call
        })
        
        return recommendation
        
    except Exception as e:
        logger.error(f"Error generating memo for {analysis.startup.name}: {e}")
        return Recommendation(
            startup_name=analysis.startup.name,
            call="WATCH",
            rationale="Error generating memo - review analysis",
            key_catalysts=[],
            analysis=analysis
        )


def format_memo_markdown(recommendation: Recommendation) -> str:
    """Format recommendation as a markdown memo."""
    analysis = recommendation.analysis
    
    memo = f"""# {analysis.startup.name}

**Recommendation: {recommendation.call}**

---

## Quick Take
{recommendation.rationale}

---

## Company Details
- **Website:** {analysis.startup.website or "N/A"}
- **Description:** {analysis.startup.description}
- **Source:** {analysis.startup.source} ({analysis.startup.freshness_signal or "unknown signal"})

---

## Analysis

### Team
{analysis.team.founder_backgrounds}
- Prior Exits: {analysis.team.prior_exits or "Not identified"}
- Technical Depth: {analysis.team.technical_depth or "Not assessed"}

### Product
{analysis.product.what_they_do}
- **Stage:** {analysis.product.stage}
- **Key Features:** {', '.join(analysis.product.key_features) if analysis.product.key_features else "Not detailed"}

### Market
- **Size:** {analysis.market.market_size_hint}
- **Competitive Landscape:** {analysis.market.competitive_landscape}
- **Why Now:** {analysis.market.why_now}

### Risks & Open Questions
**Key Risks:**
{chr(10).join(f"- {risk}" for risk in analysis.risks.key_risks)}

**Open Questions:**
{chr(10).join(f"- {q}" for q in analysis.risks.open_questions)}

---

## Evaluation

**Score:** {analysis.score}/100

**Rationale:** {analysis.score_rationale}

**Thesis Alignment:** {analysis.thesis_alignment}

---

## What Changes Our Mind

{chr(10).join(f"{i+1}. {catalyst}" for i, catalyst in enumerate(recommendation.key_catalysts))}

---

*Memo generated: {recommendation.analysis.startup.sourced_at.strftime('%Y-%m-%d %H:%M:%S')}*
"""
    
    return memo


def batch_generate_memos(analyses: list, thesis: str) -> list:
    """Generate memos for multiple analyses."""
    recommendations = []
    for i, analysis in enumerate(analyses):
        logger.info(f"Generating memo {i+1}/{len(analyses)}: {analysis.startup.name}")
        rec = generate_memo(analysis, thesis)
        recommendations.append(rec)
    
    log_process_step("recommendation", "batch_memo_generation_completed", {
        "total_memos": len(recommendations)
    })
    
    return recommendations
