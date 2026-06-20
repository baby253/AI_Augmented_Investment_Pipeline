# Investment Pipeline - AI-Augmented Startup Triage

A three-stage pipeline that automates the early triage of startup candidates for VC partners.

**Stages:**
1. **Sourcing** - Collect 10-20 startup candidates from public sources (Hacker News, Y Combinator)
2. **Analysis** - Evaluate each startup against your investment thesis using Claude
3. **Recommendation** - Generate one-page memos with structured calls (Pass/Watch/Take a meeting)

## Quick Start

### Setup

```bash
# 1. Clone and navigate to project
cd AI_Augmented_Investment_Pipeline

# 2. Create virtual environment
python -m venv venv
source venv/Scripts/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -e .

# 4. Configure API key
cp .env.example .env
# Edit .env and add your Anthropic API key
```

### Run the Pipeline

```bash
python -m src.main \
  --query "AI agents for SMBs" \
  --thesis "B2B AI tools with product-market fit signals and technical founding teams"
```

This will:
1. Source ~20 relevant startups
2. Analyze each against your thesis using Claude
3. Generate memos with recommendations
4. Save all outputs to `outputs/`

**Output structure:**
```
outputs/
├── memos/
│   ├── startup_1.md
│   ├── startup_2.md
│   └── ...
├── analysis_YYYYMMDD_HHMMSS.json     # Full analysis data
└── run_YYYYMMDD_HHMMSS.json          # Pipeline metadata
```

## Architecture

### Clean Stage Separation

```
Input Query
    ↓
[SOURCING] → Startup objects {name, website, description, signal}
    ↓
[ANALYSIS] → AnalysisResult {team, product, market, risks, score}
    ↓
[RECOMMENDATION] → Recommendation {call, memo, catalysts}
    ↓
Output: Markdown memos + JSON data
```

**Key design principles:**
- Each stage is independent and replayable
- All decisions logged to `.process_logs/` for transparency
- Claude is used only where it adds value (analysis, memo generation)
- Web scraping/data collection is stateless

### Data Models

**Startup** - Raw candidate with sourcing metadata
- `name, website, description, founders, team_signal, freshness_signal, source, sourced_at`

**AnalysisResult** - Structured evaluation
- `team: {founder_backgrounds, prior_exits, technical_depth}`
- `product: {what_they_do, key_features, stage}`
- `market: {market_size_hint, competitive_landscape, why_now}`
- `risks: {key_risks[], open_questions[]}`
- `score: 0-100, score_rationale, thesis_alignment`

**Recommendation** - Final call
- `startup_name, call: Pass|Watch|Take a meeting, rationale, key_catalysts[]`

## AI Workflow

This project demonstrates AI-augmented development:

### Where Claude is Used
1. **Analysis Stage** - Structured evaluation of each startup
   - Input: Startup data + investment thesis
   - Output: JSON with team/product/market/risk assessment + score
   - Reasoning: Claude provides flexible, thesis-aware analysis

2. **Recommendation Stage** - One-page memos
   - Input: Analysis results + context
   - Output: Markdown memo + specific catalysts for reconsideration
   - Reasoning: Claude is good at concise summarization and persuasive writing

### Process Visibility
All decisions and API calls are logged:
- `.process_logs/process_trace.jsonl` - Line-delimited JSON of every step
- Each stage logs: start, progress, completion with relevant data
- Allows post-hoc reconstruction of what happened and why

### How We Scoped This
1. Chose Hacker News + Y Combinator as sources (free, no auth, good signal)
2. Limited to 10-20 startups per run (depth over breadth)
3. Structured outputs so memos are actually skimmable (partner-friendly)
4. No database/queue/frontend - just CLI input, file output
5. Specific investment thesis (not generic "good companies")

## Configuration

### Investment Thesis
Your thesis affects scoring heavily. Good examples:
- "B2B AI tools with PMF signals and technical founders"
- "Climate tech companies with government/regulatory tailwinds"
- "Developer-focused SaaS with clear adoption path"

Bad examples:
- "Good companies" (meaningless)
- "Anything on Product Hunt" (too broad)

### Sources
Configure which sources to use:
```bash
python -m src.main --sources "hacker_news,yc" --query "..." --thesis "..."
```

Supported sources:
- `hacker_news` - "Show HN" posts with community signal
- `yc` - Y Combinator directory (portfolio companies)

## Output Quality

Each memo includes:
- **Executive summary** - What they do, why it matters
- **The bet** - What makes this valuable
- **The concern** - Key risks or open questions
- **The call** - Pass / Watch / Take a meeting
- **Change of mind catalysts** - 2-3 specific things that would flip the call

All claims are sourced back to the analysis with reasoning visible.

## Process & Transparency

This repo demonstrates how AI was used in development:

1. **Sourcing module** - Stateless scrapers, no magic
2. **Analysis module** - Clear Claude prompts (visible in code)
3. **Recommendation module** - Specific structure for memos (visible in code)
4. **Logging** - Every step traced in JSON for audit trail
5. **Models** - Pydantic schemas that validate structure

To trace a specific startup analysis:
1. Find its memo in `outputs/memos/`
2. Check `outputs/analysis_*.json` for full scored analysis
3. Check `.process_logs/process_trace.jsonl` for step-by-step execution
4. Look at the code in `src/analysis/__init__.py` to see exactly what prompt was sent to Claude

## Extending the Pipeline

### Add a New Source
1. Create a new provider in `src/sourcing/__init__.py` inheriting `SourceProvider`
2. Implement `search(query, limit)` to return `List[Startup]`
3. Add to `source_map` in `collect_startups()`

### Customize Analysis
Edit the analysis prompt in `src/analysis/__init__.py` to:
- Weight different factors
- Add new evaluation criteria
- Adjust scoring thresholds

### Change Memo Format
Edit `format_memo_markdown()` in `src/recommendation/__init__.py` to restructure the markdown output.

## Testing

Quick validation:
```bash
# Just source and see what we find
python -c "from src.sourcing import collect_startups; print(collect_startups('AI agents', limit_per_source=3))"

# Run analysis on a single startup (see prompts, scores)
python -m src.main --query "test" --thesis "test" --limit 1
```

## Limitations & Future Work

**Current:**
- Manual thesis input (good for signal, limits automation)
- Two sources (quality over breadth)
- No market size validation (heuristic-based)
- No founder verification (sourced from website/source signals only)

**Could add:**
- Crunchbase integration for funding/team data
- GitHub API for technical signal (stars, commit activity)
- News scraping for market traction
- Batch processing with progress tracking
- Web UI for filtering/sorting memos

## Files

```
.
├── src/
│   ├── main.py                 # CLI orchestration
│   ├── config.py               # Settings and paths
│   ├── models.py               # Pydantic data models
│   ├── logger.py               # Logging setup
│   ├── sourcing/
│   │   └── __init__.py         # Startup collection (HN, YC)
│   ├── analysis/
│   │   └── __init__.py         # Claude-powered analysis
│   └── recommendation/
│       └── __init__.py         # Memo generation
├── outputs/                    # Generated memos and data
├── .process_logs/              # Execution trace (JSON)
├── pyproject.toml              # Python package config
├── .env.example                # API key template
└── README.md                   # This file
```

## Questions?

- **What does the score mean?** 0-100 rating against your stated thesis. 70+ is generally "interesting", 40+ is "worth watching".
- **Why just these sources?** Hacker News and YC are high-signal, public, and don't require auth. Easy to extend to others.
- **Can I use a different LLM?** Yes - update `client.messages.create()` in `src/analysis/__init__.py` and `src/recommendation/__init__.py` to use your model.
- **How do I verify a claim in a memo?** Check the source startup link. All analysis is based on public info + the founding signal from the source.
- **Why no database?** Keeping it simple. Outputs are version-controlled (can re-run anytime) and human-readable.
