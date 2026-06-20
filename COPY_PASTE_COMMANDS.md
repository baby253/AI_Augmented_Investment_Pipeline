# 🚀 COPY-PASTE COMMANDS (Fastest Way)

**Just open PowerShell and copy/paste these commands one by one.**

---

## COMMAND 1: Go to Project Folder

```bash
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"
```

**Copy it. Paste it. Press Enter.**

---

## COMMAND 2: Check Python

```bash
python --version
```

**Should show: Python 3.14.3**

---

## COMMAND 3: Install Packages

```bash
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```

**Wait 2 minutes for it to finish.**

---

## COMMAND 4: Edit .env File (Add Your API Key)

```bash
notepad .env
```

**Notepad opens. You'll see:**
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Do this:**
1. Delete `sk-ant-your-key-here`
2. Paste your real key from: https://console.anthropic.com/keys
3. Press Ctrl+S (save)
4. Press Ctrl+W (close)

---

## COMMAND 5: RUN THE PIPELINE

```bash
python -m src.main
```

**PowerShell will ask 2 questions:**

**Question 1:** "What topic/thesis are you researching?"
```
AI agents for SMBs
```

**Question 2:** "What's your investment thesis?"
```
B2B AI tools with product-market fit signals and technical founding teams
```

**WAIT 2-3 MINUTES** for it to finish.

---

## COMMAND 6: See Your Memos

```bash
dir outputs\memos\
```

**You'll see list of memos like:**
```
startup_1.md
startup_2.md
startup_3.md
```

---

## COMMAND 7: Read One Memo

```bash
notepad outputs\memos\startup_1.md
```

**This shows one of your generated investment memos!**

---

## ✅ DONE!

You now have:
✅ 10-20 startups sourced  
✅ Each analyzed using Claude  
✅ Professional memos generated  
✅ All in `outputs/memos/` folder

---

## 🎬 NEXT STEP: Record Video

Use these memos to make your Loom video showing the pipeline working.

See: `VIDEO_SCRIPT.md` for what to show
