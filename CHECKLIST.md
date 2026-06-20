# ✅ QUICK CHECKLIST - JUST CHECK OFF EACH STEP

**Go through this checklist. Copy/paste each command as you go.**

---

## 📋 STEP-BY-STEP CHECKLIST

### Step 1: Open PowerShell ✓
- [ ] Click Start menu
- [ ] Type: PowerShell
- [ ] Click it to open

**You should see:** `PS C:\Users\kumar>`

---

### Step 2: Navigate to Project ✓
- [ ] Copy this command:
```bash
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"
```
- [ ] Paste it (Right-click → Paste or Ctrl+V)
- [ ] Press Enter

**You should see:** The folder path appears

---

### Step 3: Install Packages ✓
- [ ] Copy this command:
```bash
pip install python-dotenv requests beautifulsoup4 anthropic pydantic feedparser click
```
- [ ] Paste it
- [ ] Press Enter
- [ ] Wait 2 minutes for: `Successfully installed...`

---

### Step 4: Get API Key ✓
- [ ] Open browser: https://console.anthropic.com/keys
- [ ] Log in to your Anthropic account
- [ ] Click "Create Key"
- [ ] Copy the key (looks like: `sk-ant-abc123xyz...`)
- [ ] Keep it in clipboard

---

### Step 5: Add API Key to .env ✓
- [ ] Copy this command:
```bash
notepad .env
```
- [ ] Paste it in PowerShell
- [ ] Press Enter

**Notepad opens:**
- [ ] Find: `sk-ant-your-key-here`
- [ ] Delete it (select it, press Delete)
- [ ] Paste your API key (Ctrl+V)
- [ ] Save file (Ctrl+S)
- [ ] Close Notepad (Ctrl+W)

**File should now show your real key**

---

### Step 6: Run Pipeline ✓
- [ ] Copy this command:
```bash
python -m src.main
```
- [ ] Paste it in PowerShell
- [ ] Press Enter

**PowerShell will ask 2 questions**

---

### Step 7: Answer Question 1 ✓
**PowerShell asks:** "What topic/thesis are you researching?"

- [ ] Type exactly:
```
AI agents for SMBs
```
- [ ] Press Enter

---

### Step 8: Answer Question 2 ✓
**PowerShell asks:** "What's your investment thesis?"

- [ ] Type exactly:
```
B2B AI tools with product-market fit signals and technical founding teams
```
- [ ] Press Enter

---

### Step 9: Wait for Pipeline ✓
- [ ] Watch PowerShell output
- [ ] You should see:
  - `[STAGE 1] SOURCING` → `✓ Found 15 startups`
  - `[STAGE 2] ANALYSIS` → `✓ Analyzed 14 startups`
  - `[STAGE 3] RECOMMENDATION` → `✓ Generated 14 memos`
- [ ] Wait 2-3 minutes total
- [ ] See: `PIPELINE COMPLETE`

---

### Step 10: View Your Memos ✓
- [ ] Copy this command:
```bash
dir outputs\memos\
```
- [ ] Paste it
- [ ] Press Enter

**You should see:** List of memo files (startup_1.md, startup_2.md, etc.)

---

### Step 11: Read One Memo ✓
- [ ] Copy this command:
```bash
notepad outputs\memos\startup_1.md
```
- [ ] Paste it
- [ ] Press Enter

**Notepad opens showing a professional investment memo!**

---

## 🎉 COMPLETE!

- [ ] All steps done
- [ ] Memos generated
- [ ] Pipeline working

✅ **Your pipeline is running successfully!**

---

## 🎬 NEXT STEPS

- [ ] Record Loom video (use `VIDEO_SCRIPT.md`)
- [ ] Create GitHub repo
- [ ] Add collaborators
- [ ] Submit links

---

## ⚠️ TROUBLESHOOTING

### If you get "ModuleNotFoundError"
```bash
pip install anthropic pydantic click
```

### If you get "ANTHROPIC_API_KEY not set"
- Run: `notepad .env`
- Make sure it has your real key
- Save and try again

### If you see "No startups found"
- Check internet connection
- Wait a minute
- Try running the pipeline again

---

## ✅ TIMING

- Installation: **2 minutes**
- Setup: **2 minutes**
- Running: **2-3 minutes**
- **TOTAL: 6-7 minutes**

---

**You're ready. Start now. Check off each step.** ✅🚀
