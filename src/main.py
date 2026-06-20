"""Main CLI orchestration."""
import sys
import json
from pathlib import Path
from datetime import datetime
from typing import Optional
import click

from src.sourcing import collect_startups
from src.analysis import batch_analyze
from src.recommendation import batch_generate_memos, format_memo_markdown
from src.models import PipelineRun
from src.config import settings
from src.logger import setup_logger, log_process_step

logger = setup_logger(__name__)


@click.command()
@click.option(
    "--query",
    prompt="What topic/thesis are you researching?",
    help="Search query for startups (e.g., 'AI agents for SMBs')"
)
@click.option(
    "--thesis",
    prompt="What's your investment thesis?",
    help="Your specific investment thesis (will affect scoring)"
)
@click.option(
    "--sources",
    default="hacker_news,yc",
    help="Comma-separated sources: hacker_news,yc"
)
@click.option(
    "--limit",
    default=10,
    type=int,
    help="Number of startups per source"
)
@click.option(
    "--output-dir",
    default=None,
    help="Output directory for memos (default: outputs/)"
)
def run_pipeline(query: str, thesis: str, sources: str, limit: int, output_dir: Optional[str]):
    """
    Run the complete investment pipeline: source → analyze → recommend.
    
    Example:
        python -m src.main --query "AI agents for SMBs" --thesis "B2B AI tools with 10%+ MoM growth"
    """
    
    output_path = Path(output_dir or settings.outputs_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    run_metadata = PipelineRun(query=query)
    
    logger.info("=" * 80)
    logger.info(f"Starting pipeline run: {query}")
    logger.info(f"Thesis: {thesis}")
    logger.info("=" * 80)
    
    log_process_step("pipeline", "started", {
        "query": query,
        "thesis": thesis,
        "sources": sources.split(","),
        "limit": limit
    })
    
    # STAGE 1: SOURCING
    logger.info("\n[STAGE 1] SOURCING - Collecting startups...")
    source_list = [s.strip() for s in sources.split(",")]
    startups = collect_startups(query, sources=source_list, limit_per_source=limit)
    run_metadata.startups_found = len(startups)
    
    if not startups:
        logger.error("No startups found. Exiting.")
        return
    
    logger.info(f"✓ Found {len(startups)} startups")
    
    # STAGE 2: ANALYSIS
    logger.info("\n[STAGE 2] ANALYSIS - Analyzing startups...")
    analyses = batch_analyze(startups, thesis)
    run_metadata.analyses_completed = len(analyses)
    
    if not analyses:
        logger.error("No successful analyses. Exiting.")
        return
    
    logger.info(f"✓ Analyzed {len(analyses)} startups")
    
    # STAGE 3: RECOMMENDATION
    logger.info("\n[STAGE 3] RECOMMENDATION - Generating memos...")
    recommendations = batch_generate_memos(analyses, thesis)
    run_metadata.recommendations_generated = len(recommendations)
    
    logger.info(f"✓ Generated {len(recommendations)} memos")
    
    # SAVE OUTPUTS
    logger.info("\n[OUTPUT] Saving results...")
    
    # Save individual memos
    memos_dir = output_path / "memos"
    memos_dir.mkdir(exist_ok=True)
    
    memo_files = []
    for rec in recommendations:
        memo_text = format_memo_markdown(rec)
        filename = rec.startup_name.lower().replace(" ", "_").replace("/", "_")[:50]
        memo_path = memos_dir / f"{filename}.md"
        
        with open(memo_path, "w") as f:
            f.write(memo_text)
        
        memo_files.append(str(memo_path))
        logger.info(f"  Saved: {memo_path}")
    
    # Save pipeline metadata
    metadata_path = output_path / f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(metadata_path, "w") as f:
        json.dump({
            "query": run_metadata.query,
            "timestamp": run_metadata.timestamp.isoformat(),
            "startups_found": run_metadata.startups_found,
            "analyses_completed": run_metadata.analyses_completed,
            "recommendations_generated": run_metadata.recommendations_generated,
            "thesis": thesis,
            "sources": source_list,
            "memo_files": memo_files
        }, f, indent=2)
    
    logger.info(f"  Saved metadata: {metadata_path}")
    
    # Save full analysis JSON for reference
    analysis_json_path = output_path / f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(analysis_json_path, "w") as f:
        json.dump([r.model_dump() for r in recommendations], f, indent=2)
    
    logger.info(f"  Saved full analysis: {analysis_json_path}")
    
    # Summary
    logger.info("\n" + "=" * 80)
    logger.info("PIPELINE COMPLETE")
    logger.info("=" * 80)
    logger.info(f"Results saved to: {output_path}")
    logger.info(f"Generated {len(recommendations)} memos in: {memos_dir}")
    
    # Show summary table
    logger.info("\nSummary by Recommendation:")
    calls = {}
    for rec in recommendations:
        call = rec.call
        calls[call] = calls.get(call, 0) + 1
    
    for call, count in sorted(calls.items()):
        logger.info(f"  {call}: {count}")
    
    log_process_step("pipeline", "completed", {
        "startups_found": run_metadata.startups_found,
        "analyses_completed": run_metadata.analyses_completed,
        "recommendations_generated": run_metadata.recommendations_generated,
        "output_path": str(output_path)
    })


if __name__ == "__main__":
    run_pipeline()
