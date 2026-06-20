# 🚀 RUN PIPELINE NOW - COPY/PASTE COMMANDS

**You are in the right directory. Follow these steps in PowerShell:**

---

## STEP 1: Check Python Version (should work)

```bash
python --version
```

Expected output: `Python 3.14.3` or similar ✅

---

## STEP 2: Install All Dependencies (Copy & Paste)

```bash
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```

Wait for it to finish. You'll see:
```
Successfully installed python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```

---

## STEP 3: SET UP YOUR API KEY (IMPORTANT!)

### Option A: Edit .env file directly

```bash
notepad .env
```

This opens Notepad. You'll see:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Replace** `sk-ant-your-key-here` with your **REAL API KEY** from:
👉 https://console.anthropic.com/keys

**Steps:**
1. Go to https://console.anthropic.com/keys
2. Copy your API key (it looks like: `sk-ant-abc123xyz...`)
3. Back in Notepad, replace the placeholder
4. Press Ctrl+S (save)
5. Close Notepad

### Option B: Set API Key in Terminal (if Option A doesn't work)

```bash
$env:ANTHROPIC_API_KEY="sk-ant-YOUR-KEY-HERE"
```

Replace `sk-ant-YOUR-KEY-HERE` with your real key from the link above.

---

## STEP 4: RUN THE PIPELINE

```bash
python -m src.main
```

**The pipeline will ask you 2 questions.**

**Question 1: "What topic/thesis are you researching?"**
Type this exactly:
```
AI agents for SMBs
```

**Question 2: "What's your investment thesis?"**
Type this exactly:
```
B2B AI tools with product-market fit signals and technical founding teams
```

Press Enter after each answer.

---

## WAIT FOR COMPLETION

You'll see output like this:

```
================================================================================
Starting pipeline run: AI agents for SMBs
Thesis: B2B AI tools with product-market fit signals and technical founding teams
================================================================================

[STAGE 1] SOURCING - Collecting startups...
✓ Found 15 startups

[STAGE 2] ANALYSIS - Analyzing startups...
✓ Analyzed 14 startups

[STAGE 3] RECOMMENDATION - Generating memos...
✓ Generated 14 memos

[OUTPUT] Saving results...
  Saved: C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline\outputs\memos\startup_1.md
  Saved: C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline\outputs\memos\startup_2.md
  ...

================================================================================
PIPELINE COMPLETE
================================================================================
Results saved to: outputs/
Generated 14 memos in: outputs/memos/

Summary by Recommendation:
  PASS: 3
  WATCH: 7
  TAKE A MEETING: 5
```

**✅ DONE!** Your memos are now in: `outputs/memos/`

---

## STEP 5: CHECK YOUR RESULTS

### See all memos generated:
```bash
dir outputs\memos\
```

You'll see files like:
```
startup_1.md
startup_2.md
startup_3.md
...
```

### Read one memo:
```bash
notepad outputs\memos\startup_1.md
```

You'll see a professional memo with:
- Company name
- Recommendation (PASS, WATCH, or TAKE A MEETING)
- Analysis (team, product, market, risks)
- Score and rationale
- Catalysts (what would change our mind)

---

## ✅ ALL COMMANDS IN ORDER (Just copy & paste)

```bash
# Navigate to project (if not already there)
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"

# Check Python
python --version

# Install dependencies
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click

# Edit .env file
notepad .env
# (Replace sk-ant-your-key-here with your real key)
# (Save and close)

# Run pipeline
python -m src.main

# When prompted:
# Input 1: AI agents for SMBs
# Input 2: B2B AI tools with product-market fit signals and technical founding teams

# View results
dir outputs\memos\
notepad outputs\memos\startup_1.md
```

---

## ⚠️ TROUBLESHOOTING

### "ModuleNotFoundError: No module named 'anthropic'"
👉 Run the pip install command again:
```bash
pip install anthropic pydantic click requests beautifulsoup4 python-dotenv feedparser
```

### "ANTHROPIC_API_KEY not set"
👉 Your .env file doesn't have the key. Edit it:
```bash
notepad .env
# Add your real key, save, close
# Re-run: python -m src.main
```

### "No startups found"
👉 Check internet connection and try again. Sometimes HN API is slow.

### "python command not found"
👉 Try: `python3 -m src.main` (some systems use python3)

---

## 🎯 EXPECTED TIMELINE

- Install packages: **2 minutes**
- Set API key: **1 minute**
- Run pipeline: **2-3 minutes** (depends on Claude API speed)
- **TOTAL: 5-6 minutes**

---

## 📊 WHAT YOU'LL GET

After running, you'll have:

✅ 10-20 startups sourced from HN + YC  
✅ Each analyzed against your thesis  
✅ Scoring based on thesis alignment  
✅ One-page memos with investment calls  
✅ Everything saved to `outputs/` folder  

---

## 🎬 READY? START NOW

1. Copy the commands above
2. Paste in your PowerShell terminal
3. Follow the prompts
4. Wait for completion
5. Check your memos in `outputs/memos/`

**Go!** 🚀
