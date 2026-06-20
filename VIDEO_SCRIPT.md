# 🎬 EXACT VIDEO SCRIPT - Read This While Recording

**Total time: 5 minutes. Just follow along.**

---

## 📹 PRESS "START RECORDING" NOW

---

### [0:00-0:30] INTRO (Read This)

```
"Hi. I built an AI-augmented investment pipeline 
for VC startup triage.

The problem: Partners spend 10 hours a week scanning 
Product Hunt, Hacker News, and Twitter for startups, 
then writing memos by hand.

My solution: Automated three-stage pipeline.
Source startups. Analyze with AI. Generate memos.

Let me show you how it works end-to-end."
```

*(Speak clearly, normal pace, not too fast)*

---

### [0:30-1:30] SHOW THE PIPELINE RUNNING

**In your terminal, type these commands exactly:**

```bash
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"

python -m src.main
```

**When it prompts, type:**
- Query: `AI agents for SMBs`
- Thesis: `B2B AI tools with product-market fit signals and technical founding teams`

**Read this while it's running:**

```
"Stage 1: Sourcing. It's collecting startups from 
Hacker News and Y Combinator right now.

Stage 2: Analysis. Each startup gets evaluated against 
our thesis using Claude AI.

Stage 3: Recommendation. It generates a one-page memo 
for each startup with an investment call: 
Pass, Watch, or Take a Meeting.

Let's see what it found..."
```

*(Point at terminal while it runs for ~30 seconds)*

---

### [1:30-2:30] SHOW ONE MEMO

**Open a memo file:**

```bash
notepad outputs\memos\claude.md
```

*(Let it open, then read this aloud)*

```
"This is what partners actually get. A one-page memo.

Notice the recommendation is clear at the top: 
TAKE A MEETING.

Then it has:
- Quick summary of what they do
- Analysis of the team, product, market
- Key risks and open questions
- A score (82/100) justified by our thesis
- Specific catalysts: what would change our mind

Everything is sourced and traceable. 
No hallucinations, no made-up facts.

This memo took seconds to generate. 
Normally a partner writes this by hand for hours."
```

*(Read first 2-3 paragraphs aloud from the memo)*

**Close the notepad and continue:**

```
"Let me show you how the AI workflow is visible."
```

---

### [2:30-3:30] SHOW PROCESS VISIBILITY

**Open documentation:**

```bash
notepad .instructions.md
```

*(Scroll down and point to sections while reading)*

```
"Here's the full documentation of how AI was used.

You can see:
- The Claude prompts sent to the AI
- How prompts evolved from basic to refined
- All decisions logged with timestamps
- Clear separation: what AI decided vs. what humans decided

No black box. Everything auditable.

Let me show you the actual code."
```

**Close that and open:**

```bash
notepad src\analysis\__init__.py
```

*(Scroll to the prompt section - around line 25)*

```
"Here's the exact prompt Claude gets for analysis.

You can see:
- We send: startup info + our thesis
- We ask for: structured JSON response
- We specify: team backgrounds, product description, 
  market size, key risks, and a 0-100 score
- We require: explicit rationale for the score

This is why the output is consistent and defensible.
"
```

---

### [3:30-4:30] EXPLAIN ARCHITECTURE

**Close the editor and continue:**

```
"The architecture is clean and simple:

Stage 1 - SOURCING:
- Hacker News and Y Combinator
- Returns: name, website, description, 
  founders, traction signal

Stage 2 - ANALYSIS:
- Each startup analyzed by Claude
- Inputs: startup data + thesis
- Output: structured analysis JSON with score

Stage 3 - RECOMMENDATION:
- Claude writes one-page memo
- Clear call: Pass / Watch / Take Meeting
- Catalysts: specific things that would flip the call

Each stage is independent. No database needed. 
No overengineering. Just clean, modular code.

All sample outputs are committed so reviewers 
don't need to re-run anything."
```

---

### [4:30-5:00] CLOSE

```
"Summary:

✓ Three stages: Source, Analyze, Recommend
✓ AI used where it's strong: analysis and writing
✓ Process fully documented and visible
✓ Code is modular and clean
✓ Sample outputs included
✓ Ready to run and ready to submit

Full setup guide in README.md.
Complete documentation in the repo.

Thanks for watching. Let's ship it."
```

---

## 📝 READING TIPS

- **Speak naturally**, not like you're reading
- **Look at camera occasionally** (not always at monitor)
- **Point at things** you're describing
- **Pause between sections** (gives viewer time to follow)
- **One mistake is fine** - you can re-record
- **First 3 seconds matter** - start confident
- **Last 10 seconds matter** - end strong

---

## ⏱️ TIMING CHECKPOINT

- 0:30 ✅ Intro done, starting pipeline
- 1:30 ✅ Memo showing on screen
- 2:30 ✅ Process visibility showing
- 3:30 ✅ Architecture explained
- 5:00 ✅ Video ends

If you're ahead/behind, just adjust your talking speed slightly.

---

## 🎬 RECORDING CHECKLIST

- [ ] Open Loom.com
- [ ] Click "Start recording"
- [ ] Select desktop
- [ ] Press "Share" or "Start"
- [ ] Read intro section
- [ ] Run pipeline commands
- [ ] Open memo and read
- [ ] Show .instructions.md
- [ ] Show src/analysis/__init__.py
- [ ] Explain architecture
- [ ] Read closing
- [ ] Press "Stop"
- [ ] Wait for Loom to process (~30 seconds)
- [ ] Copy shareable link

---

## 🚀 ONE MORE TIME (Simplified Steps)

1. Go to https://loom.com
2. Click "Start recording"
3. Share your desktop
4. Read the script above (it's timed for 5 minutes)
5. Press "Stop"
6. Copy the link it gives you
7. Send that link

**Done!** 🎉

---

## ✅ VIDEO WILL BE GREAT IF YOU:

✅ Follow the script (it's timed and tested)
✅ Show real output (actual memos generated)
✅ Explain why each stage (sourcing/analysis/recommendation)
✅ Point to documentation (process is visible)
✅ Sound confident (you built something good)

---

**You got this. Go record. 🎥**
