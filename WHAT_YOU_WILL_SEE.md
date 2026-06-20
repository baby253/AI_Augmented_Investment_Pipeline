# 👀 WHAT YOU'LL SEE ON SCREEN (Step By Step)

**Follow along with what you'll actually see in PowerShell**

---

## AFTER STEP 1: PowerShell Opens

You'll see:
```
Windows PowerShell
Copyright (C) Microsoft Corporation. All rights reserved.

PS C:\Users\kumar>
```

✅ Good. Close any existing windows.

---

## AFTER STEP 2: You Paste the cd Command

You typed:
```bash
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"
```

You'll see:
```
PS C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline>
```

✅ Good. You're in the right folder.

---

## AFTER STEP 3: Install Packages (First 10 seconds)

You typed:
```bash
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```

You'll see:
```
Collecting python-dotenv
  Using cached python_dotenv-1.0.0-py3-none-any.whl (15 kB)
Collecting requests
  Using cached requests-2.31.0-py3-none-any.whl (62 kB)
...
```

✅ Good. It's downloading. **Wait 2 minutes.**

---

## AFTER STEP 3: Install Packages (Final - after 2 minutes)

You'll see:
```
Successfully installed python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click

PS C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline>
```

✅ Good. All packages installed.

---

## AFTER STEP 4: You Got Your API Key

You went to: https://console.anthropic.com/keys

You see something like:
```
sk-ant-abc123xyz456def789ghi...
```

✅ Good. You copied it. It's in your clipboard.

---

## AFTER STEP 5: notepad .env Opens

You typed:
```bash
notepad .env
```

Notepad opens showing:
```
# Anthropic API Key (Claude)
ANTHROPIC_API_KEY=sk-ant-your-key-here

# Optional: For sourcing from external APIs
HACKER_NEWS_URL=https://news.ycombinator.com
CRUNCHBASE_KEY=optional_key

# Pipeline config
BATCH_SIZE=10
MAX_RETRIES=3
LOG_LEVEL=INFO
```

You need to:
1. Find the line: `ANTHROPIC_API_KEY=sk-ant-your-key-here`
2. Delete `sk-ant-your-key-here`
3. Paste your API key (Ctrl+V)

It should now look like:
```
ANTHROPIC_API_KEY=sk-ant-abc123xyz456def...
```

Then press Ctrl+S (save) and close Notepad.

✅ Good. API key saved.

---

## AFTER STEP 6: Run Pipeline

You typed:
```bash
python -m src.main
```

You'll see:
```
What topic/thesis are you researching?: _
```

The underscore `_` shows it's waiting for you to type.

---

## AFTER STEP 7: Answer Question 1

You typed:
```
AI agents for SMBs
```

You'll see:
```
What topic/thesis are you researching?: AI agents for SMBs
What's your investment thesis?: _
```

Now it's asking the second question.

---

## AFTER STEP 7: Answer Question 2

You typed:
```
B2B AI tools with product-market fit signals and technical founding teams
```

You'll see:
```
What topic/thesis are you researching?: AI agents for SMBs
What's your investment thesis?: B2B AI tools with product-market fit signals and technical founding teams
================================================================================
Starting pipeline run: AI agents for SMBs
Thesis: B2B AI tools with product-market fit signals and technical founding teams
================================================================================
```

Then it starts running...

---

## WHILE RUNNING: Stage 1

You'll see:
```
[2026-01-20 14:32:15,123] src.sourcing - INFO - Found 10 startups from Hacker News
[2026-01-20 14:32:20,456] src.sourcing - INFO - Found 8 startups from Y Combinator

[STAGE 1] SOURCING - Collecting startups...
✓ Found 18 startups
```

✅ Good. It found startups.

---

## WHILE RUNNING: Stage 2

You'll see:
```
[STAGE 2] ANALYSIS - Analyzing startups...
Analyzing 1/18: Startup Name 1
Analyzing 2/18: Startup Name 2
Analyzing 3/18: Startup Name 3
...
✓ Analyzed 17 startups
```

✅ Good. It's analyzing. **Wait 2-3 minutes.**

---

## WHILE RUNNING: Stage 3

You'll see:
```
[STAGE 3] RECOMMENDATION - Generating memos...
Generating memo 1/17: Startup Name 1
Generating memo 2/17: Startup Name 2
...
✓ Generated 17 memos
```

✅ Good. Almost done.

---

## AFTER RUNNING: Complete

You'll see:
```
[OUTPUT] Saving results...
  Saved: C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline\outputs\memos\startup_1.md
  Saved: C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline\outputs\memos\startup_2.md
  Saved: C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline\outputs\memos\startup_3.md
  ...

================================================================================
PIPELINE COMPLETE
================================================================================
Results saved to: outputs/
Generated 17 memos in: outputs/memos/

Summary by Recommendation:
  PASS: 3
  WATCH: 9
  TAKE A MEETING: 5

PS C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline>
```

✅ **PERFECT! Pipeline is done.**

---

## FINAL STEP: View One Memo

You type:
```bash
notepad outputs\memos\startup_1.md
```

Notepad opens showing:
```
# Startup Company Name

**Recommendation: TAKE A MEETING**

---

## Quick Take
[Professional analysis...]

## Company Details
- Website: https://example.com
- Description: [What they do]

## Analysis

### Team
[Founder backgrounds...]

### Product
[What they build...]

### Market
[Market size, competition...]

### Risks
[Key risks and questions...]

---

## Evaluation

**Score:** 85/100

**Rationale:** [Why this score...]

---

## What Changes Our Mind

1. [Catalyst 1]
2. [Catalyst 2]
3. [Catalyst 3]

---

*Memo generated: 2026-01-20 14:35:22*
```

✅ **This is your investment memo!**

---

## 🎉 YOU'RE DONE!

Your memos are saved and ready.

**Next:** Record a Loom video showing this, then submit.

See: `VIDEO_SCRIPT.md` for what to show in your video.

---

## ⚠️ IF YOU SEE ERRORS

### Error: "ModuleNotFoundError: No module named 'anthropic'"
👉 The pip install didn't work. Run again:
```bash
pip install anthropic pydantic click requests beautifulsoup4 python-dotenv feedparser
```

### Error: "ANTHROPIC_API_KEY not set"
👉 Your .env file is wrong. Run:
```bash
notepad .env
```
And make sure it has your real API key.

### Error: "No startups found"
👉 Connection issue. Wait a minute and try again:
```bash
python -m src.main
```

---

**You got this. Follow along with what's on your screen.** 🚀
