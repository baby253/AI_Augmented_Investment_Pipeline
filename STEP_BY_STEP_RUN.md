# 📖 STEP-BY-STEP: RUN THE PIPELINE

**Follow these steps exactly. Copy and paste each command.**

---

## STEP 1: Open PowerShell

Click Start Menu → Type "PowerShell" → Open it

You should see:
```
PS C:\Users\kumar>
```

---

## STEP 2: Navigate to Project Folder

**Copy and paste this command:**

```bash
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"
```

Press Enter.

You should see:
```
PS C:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline>
```

✅ **YOU ARE NOW IN THE RIGHT FOLDER**

---

## STEP 3: Check Python is Installed

**Copy and paste:**

```bash
python --version
```

Press Enter.

You should see something like:
```
Python 3.14.3
```

✅ **PYTHON IS INSTALLED**

---

## STEP 4: Install Required Packages

**Copy and paste this entire command:**

```bash
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```

Press Enter and **wait 2-3 minutes** for it to finish.

You'll see:
```
Successfully installed python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```

✅ **ALL PACKAGES INSTALLED**

---

## STEP 5: Get Your API Key

**Go to this URL in your browser:**
👉 https://console.anthropic.com/keys

1. Log in to your Anthropic account
2. Click "Create Key"
3. Copy the key (it looks like: `sk-ant-abc123xyz...`)
4. **Keep it copied to clipboard**

✅ **YOU HAVE YOUR API KEY**

---

## STEP 6: Add API Key to .env File

**Back in PowerShell, type:**

```bash
notepad .env
```

Press Enter.

Notepad will open. You'll see:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Now:**
1. Select the text `sk-ant-your-key-here` (double-click it)
2. Press Delete
3. Paste your API key (Ctrl+V)

The line should now look like:
```
ANTHROPIC_API_KEY=sk-ant-abc123xyz...
```

Then:
1. Press Ctrl+S (Save)
2. Close Notepad (Ctrl+W)

✅ **API KEY SAVED**

---

## STEP 7: Run the Pipeline

**In PowerShell, type:**

```bash
python -m src.main
```

Press Enter.

**Wait a moment...**

You'll see text appearing in the terminal. Then it will ask:

```
What topic/thesis are you researching?: 
```

---

## STEP 8: Answer Question 1

Type exactly:
```
AI agents for SMBs
```

Press Enter.

---

## STEP 9: Answer Question 2

It will ask:
```
What's your investment thesis?:
```

Type exactly:
```
B2B AI tools with product-market fit signals and technical founding teams
```

Press Enter.

---

## STEP 10: Wait for Pipeline to Run

You'll see output like this:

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

**This takes 2-3 minutes. Just wait.**

When complete you'll see:
```
PIPELINE COMPLETE
================================================================================
Results saved to: outputs/
Generated 14 memos in: outputs/memos/

Summary by Recommendation:
  PASS: 3
  WATCH: 7
  TAKE A MEETING: 5
```

✅ **PIPELINE FINISHED SUCCESSFULLY!**

---

## STEP 11: View Your Generated Memos

**In the same PowerShell window, type:**

```bash
dir outputs\memos\
```

Press Enter.

You'll see a list of memo files:
```
startup_1.md
startup_2.md
startup_3.md
...
```

✅ **MEMOS CREATED**

---

## STEP 12: Read One Memo

**Type:**

```bash
notepad outputs\memos\startup_1.md
```

Press Enter.

Notepad opens and shows a professional memo:
```
# [Company Name]

**Recommendation: PASS / WATCH / TAKE A MEETING**

[Professional analysis...]
```

This is what a partner would get!

✅ **YOU CAN SEE YOUR OUTPUT**

---

## ✅ DONE!

Your pipeline is now **running successfully** and has generated **investment memos**.

All memos are saved in: `outputs\memos\`

---

## 📋 ALL COMMANDS IN ONE PLACE

If you need to run again, just copy and paste these commands in order:

```bash
# 1. Go to project folder
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"

# 2. Check Python
python --version

# 3. Install packages (if not already installed)
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click

# 4. Open .env and add API key
notepad .env
# (Replace sk-ant-your-key-here with your real key, save and close)

# 5. Run pipeline
python -m src.main

# 6. When asked:
# Input 1: AI agents for SMBs
# Input 2: B2B AI tools with product-market fit signals and technical founding teams

# 7. View results
dir outputs\memos\

# 8. Read a memo
notepad outputs\memos\startup_1.md
```

---

## ❓ IF YOU GET ERRORS

### Error: "ModuleNotFoundError"
👉 Run the pip install command again:
```bash
pip install anthropic pydantic click requests beautifulsoup4 python-dotenv feedparser
```

### Error: "ANTHROPIC_API_KEY not set"
👉 Your .env file is missing the key:
```bash
notepad .env
# Add your real key from https://console.anthropic.com/keys
# Save and close
# Re-run: python -m src.main
```

### Error: "No startups found"
👉 Check internet connection. Try again. Sometimes HN API is slow.

---

## 🎯 EXPECTED TIME

- Step 1-2: 1 minute
- Step 3: 30 seconds
- Step 4: 2 minutes
- Step 5: 1 minute
- Step 6: 1 minute
- Step 7-10: 2-3 minutes (pipeline runs)
- Step 11-12: 1 minute

**TOTAL: ~8-10 minutes**

---

## 🎉 YOU'RE DONE!

Pipeline is running and generating professional investment memos!

Next: Record a video showing this working, then submit. 🚀
