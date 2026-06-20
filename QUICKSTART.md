# Quick Start Guide

## Installation (3 minutes)

```bash
# 1. Navigate to project
cd AI_Augmented_Investment_Pipeline

# 2. Create and activate virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -e .

# 4. Set up API key
cp .env.example .env
# Edit .env and replace ANTHROPIC_API_KEY with your actual key from https://console.anthropic.com/
```

## Run the Pipeline (2 minutes)

```bash
python -m src.main \
  --query "AI agents for SMBs" \
  --thesis "B2B AI tools with product-market fit signals and technical founding teams" \
  --limit 10
```

This will:
1. Search Hacker News and Y Combinator for ~20 startups matching your query
2. Analyze each one against your thesis using Claude
3. Generate one-page memos with Pass/Watch/Take a Meeting recommendations
4. Save everything to `outputs/`

## What You Get

**For each startup:**
- `outputs/memos/startup_name.md` — One-page partner memo (readable in 60 seconds)
- `outputs/analysis_TIMESTAMP.json` — Full structured analysis data
- `outputs/run_metadata.json` — Pipeline metadata and summary

**Example:**
```bash
# Read a memo
cat outputs/memos/claude.md

# Check the structured data
cat outputs/analysis_*.json | jq '.[0]'

# See the execution trace
cat .process_logs/process_trace.jsonl | jq '.step' | sort | uniq -c
```

## Understand What's Inside

- **src/main.py** — CLI entry point (run this)
- **src/sourcing/** — Finds startups (Hacker News, Y Combinator)
- **src/analysis/** — Scores them using Claude
- **src/recommendation/** — Generates memos
- **.process_logs/** — Step-by-step execution trace
- **README.md** — Full documentation
- **PROCESS.md** — How decisions were made
- **.instructions.md** — How AI was used in development

## Customize It

**Change the thesis:**
```bash
python -m src.main \
  --query "Climate tech with regulatory tailwinds" \
  --thesis "Climate companies with government/regulatory support and $100M+ TAM"
```

**Use different sources:**
```bash
python -m src.main \
  --query "your topic" \
  --thesis "your thesis" \
  --sources "hacker_news"  # or "yc" or "hacker_news,yc"
```

**Get more or fewer startups:**
```bash
python -m src.main \
  --query "..." \
  --thesis "..." \
  --limit 5  # Find 5 per source (default: 10)
```

## See Process & AI Workflow

To understand how this was built with AI:

1. **Read the prompts** (visible in code):
   ```bash
   grep -A 30 "Analyze this startup" src/analysis/__init__.py
   ```

2. **Check execution trace**:
   ```bash
   cat .process_logs/process_trace.jsonl | jq '.'
   ```

3. **Review decision-making**:
   ```bash
   cat PROCESS.md      # How decisions were made
   cat .instructions.md  # How AI was used
   ```

4. **Validate output**:
   - Open any memo in `outputs/memos/`
   - Check it's skimmable and the score makes sense
   - Review the analysis JSON for reasoning

## Troubleshooting

**"ModuleNotFoundError: No module named 'anthropic'"**
→ Run: `pip install -e .`

**"ANTHROPIC_API_KEY not set"**
→ Edit `.env` file and add your actual API key

**"No startups found"**
→ Check internet connection (sourcing requires web scraping)
→ Try a different query (some queries return no HN/YC results)

**Memo scores seem off**
→ Review your thesis - unclear thesis = unclear scores
→ Edit the scoring prompt in `src/analysis/__init__.py`

## Next Steps

1. **Run it** — Pick a topic and let it find startups
2. **Read the memos** — See if they're actually useful
3. **Validate one** — Cross-check analysis against real company info
4. **Modify** — Change thesis, add sources, edit prompts
5. **Deploy** — Add to your workflow (cron job, Slack integration, etc.)

## Questions?

- See README.md for architecture and philosophy
- See PROCESS.md for decision-making rationale
- See .instructions.md for AI workflow details
- Check src/ code comments for implementation details
