# 🎥 END-TO-END GUIDE: Run Pipeline + Record Video

## PART 1: RUN THE PIPELINE END-TO-END

### Step 1: Open Terminal and Navigate to Project
```bash
# Open PowerShell and go to project directory
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"
```

### Step 2: Verify Python Installation
```bash
# Check Python version (should be 3.10+)
python --version
```

Expected output: `Python 3.14.3` or similar ✅

### Step 3: Install Dependencies (One-Time Setup)
```bash
# Install all required packages
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```

Wait for completion. You'll see:
```
Successfully installed python-dotenv requests beautifulsoup4 anthropic pydantic...
```

### Step 4: Set Up API Key
```bash
# Open the .env file in a text editor
notepad .env
```

Find this line:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

Replace `sk-ant-your-key-here` with your actual API key from:
👉 https://console.anthropic.com/keys

Save and close.

### Step 5: Run the Pipeline
```bash
# Execute the complete pipeline
python -m src.main
```

The pipeline will prompt you for input. Type:

**When asked "What topic/thesis are you researching?":**
```
AI agents for SMBs
```

**When asked "What's your investment thesis?":**
```
B2B AI tools with product-market fit signals and technical founding teams
```

**Expected output:**
```
[STAGE 1] SOURCING - Collecting startups...
✓ Found 15 startups

[STAGE 2] ANALYSIS - Analyzing startups...
✓ Analyzed 14 startups

[STAGE 3] RECOMMENDATION - Generating memos...
✓ Generated 14 memos

[OUTPUT] Saving results...
  Saved: outputs/memos/startup_1.md
  Saved: outputs/memos/startup_2.md
  ...
```

### Step 6: Check the Results
```bash
# List generated memos
dir outputs\memos\

# Read one memo
notepad outputs\memos\sample_startup.md
```

You'll see professional memos like the samples in `outputs/memos/claude.md`

---

## PART 2: RECORD VIDEO SCREEN RECORDING

### Option A: Use Loom.com (EASIEST - Recommended)

#### Step 1: Go to Loom
1. Open browser: https://loom.com
2. Click **"Sign up"** or **"Log in"** (free account)
3. Click **"Start recording"** button

#### Step 2: Set Up Screen Share
1. Click **"Start recording"** 
2. Select your screen (entire desktop)
3. Click **"Share"** or **"Start recording"**

#### Step 3: Follow This Script (5 minutes)

**[0:00-0:30] Intro**
```
"Hi. I built an AI-augmented investment pipeline for VC startup triage.
It automatically sources startups, analyzes them using Claude, and 
generates one-page partner memos with investment recommendations.

Let me show you how it works end-to-end."
```

**[0:30-1:30] Show Sourcing & Analysis Running**
```
Clear terminal and run:
python -m src.main

When prompted:
- Query: "AI agents for SMBs"
- Thesis: "B2B AI tools with technical founders"

Point to output and say:
"It's collecting startups from Hacker News and Y Combinator...
now analyzing each one against our thesis using Claude...
generating memos with clear investment recommendations."

Let it run for ~30 seconds so viewer sees the process.
```

**[1:30-2:30] Show Output - Open One Memo**
```
Stop the recording temporarily or wait for completion.

Then open one memo:
notepad outputs\memos\sample_memo.md

Read the first 2 paragraphs aloud:
"This is what a partner actually gets. A one-page memo.
Notice the recommendation is clear: PASS, WATCH, or TAKE A MEETING.
The reasoning is specific - team analysis, product assessment, 
market analysis, risks, and a score justified by our thesis."
```

**[2:30-3:30] Show Documentation - Proof of Process**
```
Open .instructions.md:
notepad .instructions.md

Point to sections and say:
"This shows exactly how AI was used. The prompts are visible in the code,
the decision-making is documented, and the execution is fully traced.
No black box - everything is auditable."
```

**[3:30-4:30] Show Code - Architecture**
```
Open src\analysis\__init__.py:
notepad src\analysis\__init__.py

Point to the Claude prompt and say:
"Here's the exact prompt Claude gets for analysis. You can see:
- What data we send (startup info + thesis)
- What structure we ask for (JSON with team/product/market/risks)
- What output we expect (score 0-100 with rationale)

This is why the results are consistent and auditable."
```

**[4:30-5:00] Close**
```
"Code is modular - three independent stages (source, analyze, recommend).
All sample outputs are included so reviewers don't need to re-run.
Full documentation in README.md and QUICKSTART.md.
Ready to submit."
```

#### Step 4: Stop Recording
- Click "Stop" button in Loom
- Loom will process the video (~1 minute)
- Click "Save & Continue"

#### Step 5: Get Shareable Link
- Loom will show "Share this video"
- Click "Copy link"
- This is your video URL

---

### Option B: Use Windows 11 Built-in Screen Recorder (Free)

#### Step 1: Open Screen Recorder
```
Press: Windows Key + G
```

A game bar will appear. Click "Start recording" (red circle button).

#### Step 2: Follow the Same Script (Above)
Record your terminal running the pipeline + showing memos.

#### Step 3: Stop & Save
```
Press: Windows Key + G
Click "Stop" (red square)
```

Video saves to: `C:\Users\kumar\Videos\Captures\`

#### Step 4: Upload
- Go to https://loom.com or YouTube
- Upload the video file
- Get shareable link

---

### Option C: Use OBS Studio (Professional - Free)

#### Step 1: Download & Install
https://obsproject.com/download

#### Step 2: Set Up
1. Click "+" under "Sources"
2. Select "Display Capture"
3. Click "Start Recording"

#### Step 3: Follow the Script
(Same as Options A & B)

#### Step 4: Stop & Upload
1. Click "Stop Recording"
2. Upload to Loom or YouTube
3. Get shareable link

---

## FULL COMMAND-BY-COMMAND WALKTHROUGH

```bash
# Step 1: Navigate to project
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"

# Step 2: Check Python
python --version

# Step 3: Install packages (if not done already)
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click

# Step 4: Edit .env file and add API key
notepad .env
# Add your key, save, exit

# Step 5: Run pipeline
python -m src.main

# Step 6: Follow prompts:
# Input 1: AI agents for SMBs
# Input 2: B2B AI tools with product-market fit signals and technical founding teams

# Step 7: Wait for completion (~2-3 minutes depending on API speed)

# Step 8: View results
dir outputs\memos\
notepad outputs\memos\your_startup.md

# Step 9: Check process logs
notepad .process_logs\process_trace.jsonl
```

---

## 📹 VIDEO CONTENT CHECKLIST

When recording, make sure to show:

- [ ] ✅ Terminal with full command running
- [ ] ✅ Startup collection happening (see "Found X startups")
- [ ] ✅ Analysis running (see "Analyzed X startups")
- [ ] ✅ Memo generation (see "Generated X memos")
- [ ] ✅ One complete memo open (read first 2 paragraphs)
- [ ] ✅ .instructions.md file (showing process visibility)
- [ ] ✅ src/analysis/__init__.py (showing Claude prompt)
- [ ] ✅ Explanation of 3 stages and why they're separate
- [ ] ✅ Mention of specific thesis (not generic)
- [ ] ✅ All results saved and committed (no re-run needed)

**Total video time: 4-6 minutes ✅**

---

## 🎬 LOOM SPECIFIC TIPS

1. **Loom auto-detects voice**
   - Use a microphone or headset
   - Speak clearly and not too fast
   - Loom will transcribe (helpful for accessibility)

2. **Loom auto-uploads**
   - After recording, Loom processes automatically
   - You get a shareable link immediately
   - No need to download/upload separately

3. **Loom is free for basic use**
   - 5-minute videos: ✅ Free
   - Longer videos: 💰 Paid (but you need ~5 min)
   - No watermark for your video

4. **Share the link after recording**
   - Loom gives you a URL like: `https://loom.com/share/xxxxx`
   - You can set it to "anyone with link"
   - Send this URL when submitting

---

## 📤 WHAT TO SEND AFTER RECORDING

You'll need to submit:

1. **GitHub repository link** (private)
   - Contains: all code, sample outputs, documentation

2. **Loom video link**
   - Shows: end-to-end pipeline execution

3. **Brief cover note**
   ```
   Subject: Investment Pipeline Submission

   Hi,

   I've completed the AI-augmented investment pipeline assignment.

   Repository: [GitHub link]
   Video walkthrough: [Loom link]

   The pipeline:
   - Sources 10-20 startups from Hacker News + Y Combinator
   - Analyzes each against a specific investment thesis using Claude
   - Generates one-page partner memos with clear Pass/Watch/Take a meeting calls

   All code, sample outputs, and documentation are included.
   See README.md and QUICKSTART.md for setup instructions.
   See .instructions.md and PROCESS.md for AI workflow visibility.

   Ready for review.

   Thanks,
   [Your name]
   ```

---

## ❓ TROUBLESHOOTING

**Q: "ModuleNotFoundError: No module named 'anthropic'"**
A: Run: `pip install anthropic pydantic click requests beautifulsoup4 python-dotenv feedparser`

**Q: "ANTHROPIC_API_KEY not set"**
A: Edit `.env` file, add your real API key from https://console.anthropic.com/keys

**Q: "No startups found"**
A: 
- Check internet connection
- Try a different query (e.g., "AI tools")
- Wait a few seconds (HN API sometimes slow)

**Q: Video won't upload/save**
A: 
- Loom: Check you're logged in
- Windows Recorder: Videos auto-save to C:\Users\[name]\Videos\Captures\
- OBS: Make sure you clicked "Stop Recording" (not just paused)

**Q: How do I verify the API key is correct?**
A: Run pipeline - if it works without errors, your API key is correct.

**Q: Can I use a different topic/thesis?**
A: YES! Use any topic you want. The script is just an example.

---

## ⏱️ TIME ESTIMATE

- Install dependencies: **5 minutes** (one-time)
- Run pipeline: **2-3 minutes**
- Record video: **10 minutes** (including script reading time)
- Create GitHub repo: **5 minutes**
- **Total: ~25-30 minutes to complete submission**

---

## 🚀 YOU'RE READY

Everything is built and tested. Just:
1. Run the pipeline (follow Step 1-6 above)
2. Record video (follow Part 2)
3. Create GitHub repo and add collaborators
4. Submit links

**Go do it!** 🎬🚀
