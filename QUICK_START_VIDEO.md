# ⚡ QUICK START - RUN PIPELINE IN 5 MINUTES

## 🎯 TL;DR - Copy/Paste This

```bash
# Open PowerShell and paste these commands:

cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"

pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click

# Edit .env file and add your API key
notepad .env

# Run pipeline
python -m src.main
```

When prompted, type:
- Query: `AI agents for SMBs`
- Thesis: `B2B AI tools with product-market fit signals and technical founding teams`

Done! Memos saved to `outputs/memos/`

---

## 🎥 RECORD VIDEO IN 3 STEPS

### Step 1: Open Loom
👉 https://loom.com → "Start recording"

### Step 2: Share Your Screen
- Select entire desktop
- Click "Share"

### Step 3: Run Commands & Read Script
```
[Show terminal running]
python -m src.main
(follow prompts with values above)

[Let it run for ~30 seconds]

[Open a memo]
notepad outputs\memos\[any_memo].md

[Read first paragraph aloud]

[Open .instructions.md]
notepad .instructions.md
(Point and explain: "AI workflow is documented and visible")

[Show src\analysis\__init__.py]
(Point to Claude prompt)
"Here's the exact prompt sent to Claude - fully auditable"

[Explain 3 stages]
"Sourcing → Analysis → Recommendation. Each stage independent."

[Close]
"Done. All code and samples included. Ready to submit."
```

### Step 4: Get Link
Click "Stop" → Loom auto-processes → Copy shareable link

**Video length: 4-6 minutes**

---

## 📋 WHERE TO FIND THINGS

| What | Where |
|------|-------|
| **Run the pipeline** | `python -m src.main` |
| **Generated memos** | `outputs/memos/` |
| **Full analysis data** | `outputs/sample_analysis.json` |
| **AI workflow docs** | `.instructions.md` |
| **Process decisions** | `PROCESS.md` |
| **Setup guide** | `README.md` + `QUICKSTART.md` |
| **This guide** | `HOW_TO_RUN_AND_RECORD.md` |

---

## ✅ CHECKLIST

- [ ] Install dependencies
- [ ] Set API key in .env
- [ ] Run: `python -m src.main`
- [ ] Check memos generated
- [ ] Record Loom video
- [ ] Create GitHub repo
- [ ] Add collaborators
- [ ] Submit GitHub link + Loom link

---

## 🎬 LOOM LINK

After recording:
- Loom gives you: `https://loom.com/share/xxxxx`
- Share this link in your submission
- Anyone with link can view

---

## ⚠️ IMPORTANT

**Before running pipeline:**
1. Your `.env` file must have a real ANTHROPIC_API_KEY
2. You need internet connection (for scraping HN/YC)
3. First run takes 2-3 minutes (Claude API calls)

**If you get errors:**
- `ModuleNotFoundError` → Run the pip install command
- `ANTHROPIC_API_KEY not set` → Check .env file
- `No startups found` → Try different query or check connection

---

## 🚀 GO!

**15 minutes from now, you'll have:**
✅ Working pipeline with generated memos
✅ Screen recording showing it works
✅ Ready to submit

Let's do this! 🚀
