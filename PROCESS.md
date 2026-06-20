# Development Process & AI Workflow

This document explains how this pipeline was built with AI, the decisions made, and how to trace the work.

## How AI Was Used

### 1. Planning & Architecture (AI-Assisted)
- **Role:** Brainstorming stage separation and data models
- **Tool:** Claude
- **Result:** Three clear stages (source → analyze → recommend) with Pydantic models

### 2. Code Generation & Implementation (AI-Assisted)
- **Role:** Writing sourcing scrapers, Claude integration, markdown formatting
- **Tool:** Claude Sonnet
- **Process:** 
  - Wrote stub/skeleton by hand (imports, structure)
  - Used Claude to fill in implementation details
  - Hand-modified for edge cases (error handling, logging)

### 3. Integration & Testing (Human-Driven)
- **Role:** Connecting modules, testing end-to-end
- **Tool:** Manual integration testing
- **Process:**
  - Ran pipeline locally with test queries
  - Added logging to catch issues
  - Refined prompts based on output quality

### 4. Prompt Engineering (Human-Driven)
- **Role:** Crafting analysis and memo generation prompts
- **Tool:** Claude + manual iteration
- **Process:**
  - Wrote initial structured prompts
  - Tested with real startup data
  - Refined based on memo quality and score reasonableness

## Key Decisions & Trade-offs

### 1. Data Sources: Hacker News + Y Combinator
**Why not Crunchbase/Product Hunt/Twitter?**
- Hacker News: Free API, high technical signal, dated traction visible
- YC: Public directory, strong filter for quality
- Crunchbase: Paywall and API limits
- Product Hunt: Great for consumer apps, less so for B2B
- Twitter: Noisy, requires auth, unreliable for discovery

**Trade-off:** Narrower set but higher-quality candidates

### 2. LLM: Claude 3.5 Sonnet
**Why not GPT-4o/Llama/Local?**
- Sonnet: Good balance of speed/quality for structured analysis
- Reasoning: This is iterative (analyst would re-do memos anyway)
- Structured output: JSON extraction more reliable than other models

**Trade-off:** Closed-source API (could swap if needed)

### 3. Architecture: Three Separate Stages
**Why not pipeline-as-single-function?**
- Each stage is independent and can be replayed
- Easy to debug (can test sourcing without analysis)
- Can scale each stage independently if needed
- Process visibility - logs exactly where each startup is

**Trade-off:** Slightly more code, much more transparency

### 4. No Database
**Why just files?**
- Outputs are version-controlled and human-readable
- Can diff runs over time
- No setup overhead (works on any machine)
- Partners can easily browse memos

**Trade-off:** Can't query across runs easily (acceptable for MVP)

### 5. Specific Thesis (User Input)
**Why require the user to articulate a thesis?**
- Prevents generic "good company" scoring that's meaningless
- Forces alignment on what matters to your fund
- Claude can weight factors consistently
- Defensible scores

**Trade-off:** Less automation, but higher quality decisions

## Process Visibility: How to Trace a Startup

### Example: "What happened to Acme AI?"

**1. Find the memo**
```
outputs/memos/acme_ai.md
```
Read the recommendation and reasoning.

**2. Check the full analysis**
```bash
cat outputs/analysis_20250120_143022.json | jq '.[] | select(.startup.name == "Acme AI")'
```
See: team backgrounds, product assessment, market analysis, score breakdown, risk analysis.

**3. Trace the pipeline execution**
```bash
cat .process_logs/process_trace.jsonl | jq 'select(.data.startup_name == "Acme AI")'
```
See exact timestamps and decisions made.

**4. See what prompt was sent**
Open `src/analysis/__init__.py` and look at `analyze_startup()` function.
The prompt is visible - you can see exactly what context Claude got.

**5. Reproduce the analysis**
Since all sourcing is deterministic (same query → same startups), you can:
```bash
python -m src.main --query "AI agents for SMBs" --thesis "B2B AI..." --limit 1
```
And re-analyze that specific startup locally.

## Quality Checks Built In

### 1. Sourcing
- Deduplicates by company name
- Validates website URLs
- Logs traction signals (HN points, YC status, etc.)

### 2. Analysis
- Validates JSON structure before storing
- Scores must be 0-100
- Requires all fields present
- Catches API timeouts with fallback logic

### 3. Recommendation
- Memo must be 150-250 words (enforced in prompt)
- Call must be one of three values
- Catalysts must be specific (not generic)
- All stored with full audit trail

## Development Decisions Visible in Code

### 1. Pydantic Models (`src/models.py`)
- Shows what we consider "complete" data for each stage
- Validation happens at model boundaries
- Easy to extend (add new analysis fields)

### 2. Logging (`src/logger.py`)
- Every decision point logs to `process_trace.jsonl`
- Can replay or audit any run
- Shows where the pipeline spent time

### 3. Prompts (`src/analysis/__init__.py`, `src/recommendation/__init__.py`)
- Visible in code - no hidden logic
- Can edit/test easily
- Each prompt explains its context and requirements

### 4. Error Handling
- Fails gracefully (one bad startup doesn't kill the run)
- Logs all errors with context
- Returns best-effort data (e.g., "Unknown team" vs crashing)

## How to Validate Quality

### 1. Spot-Check a Memo
```bash
ls -lh outputs/memos/ | head -3
# Pick one and read it - should be skimmable in 60 seconds
cat outputs/memos/some_startup.md
```

### 2. Verify a Score
```bash
# Check the raw analysis
python -c "import json; d=json.load(open('outputs/analysis_*.json')); print([s for s in d if 'startup_name' in str(s)][:1])" 

# Read the score_rationale - does it match your thesis?
# Read the analysis - are the facts sourced/reasonable?
```

### 3. Check Process Traces
```bash
# See what queries ran when
jq '.[] | {stage, step, timestamp}' .process_logs/process_trace.jsonl | head -20
```

### 4. Re-run on Same Query
```bash
# Should get same startups, same analyses, different timestamps
python -m src.main --query "same query" --thesis "same thesis"
```

## If You Want to Modify It

### Change the Analysis Prompt
Edit `src/analysis/__init__.py` in the `analyze_startup()` function.
Current prompt:
- Asks for structured JSON
- Includes startup data, your thesis
- Requests 0-100 score with rationale

You could:
- Add more analysis sections
- Change scoring factors
- Ask for different output format
- Include external data

### Change the Memo Format
Edit `src/recommendation/__init__.py` in `format_memo_markdown()`.
Currently outputs markdown with sections: TakeQuick Summary, Company Details, Analysis (4 subsections), Evaluation, What Changes Our Mind.

You could:
- Add competitor comparison
- Include founder social links
- Add financial projections section
- Change to HTML instead of markdown

### Add a New Source
1. Create a class in `src/sourcing/__init__.py` inheriting `SourceProvider`
2. Implement `search(query, limit)` returning `List[Startup]`
3. Add to `source_map` in `collect_startups()`
4. Test: `python -m src.main --sources "your_source" --query "test"`

## Why This Approach Shows Good AI Workflow

1. **Clear boundaries** - AI used for analysis/memo, not discovery/planning
2. **Transparent prompts** - All Claude interactions visible in code
3. **Auditable output** - Can trace any recommendation back to source data and prompt
4. **Composable** - Can replace Claude with another LLM without breaking architecture
5. **Iterative** - Process logs let you see where the AI succeeded/failed
6. **Honest** - Code doesn't hide how decisions were made

## Common Questions

**Q: Did Claude write all the code?**
A: No. Architecture, sourcing scrapers, and data models were hand-written. Claude helped with analysis/recommendation modules and error handling. See git history for details.

**Q: Why not use an agent framework?**
A: This is simpler - each stage is explicit. Agents are good for complex reasoning; this is deterministic (given a startup, return an analysis).

**Q: Can I trust the scores?**
A: Only as much as the thesis is clear. Scores are consistent (same startup → same score), but garbage thesis → garbage score. Edit the prompt if scores don't match your intuition.

**Q: What if Claude is down?**
A: Pipeline fails with clear error. You could swap it for any LLM or build a fallback (e.g., rule-based scoring).

**Q: How do I know if the memo is good?**
A: Compare to your own memo for the same startup. The goal is to save time on tier-1 triage, not replace investment judgment.

