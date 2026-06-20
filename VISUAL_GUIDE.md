# 📊 VISUAL GUIDE - STEPS TO RUN PIPELINE

```
┌─────────────────────────────────────────────────────────────┐
│  STEP 1: OPEN POWERSHELL                                    │
│  ✅ Click Start → Type "PowerShell" → Open                  │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 2: NAVIGATE TO PROJECT                                │
│  📁 cd "c:\Users\kumar\OneDrive\Desktop\AI_..."             │
│  ✅ Press Enter                                             │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 3: CHECK PYTHON                                       │
│  🐍 python --version                                        │
│  ✅ Should show: Python 3.14.3                              │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 4: INSTALL PACKAGES                                   │
│  📦 pip install python-dotenv requests beautifulsoup4...   │
│  ⏳ Wait 2 minutes                                          │
│  ✅ Should show: "Successfully installed..."               │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 5: GET API KEY                                        │
│  🔑 Go to: https://console.anthropic.com/keys              │
│  ✅ Log in → Create key → Copy it                           │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 6: ADD API KEY TO .env                                │
│  📝 notepad .env                                            │
│  ✅ Replace "sk-ant-your-key-here" with your key            │
│  ✅ Save (Ctrl+S) → Close (Ctrl+W)                          │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 7: RUN PIPELINE                                       │
│  ▶️ python -m src.main                                      │
│  ⏳ Wait for prompts...                                     │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 8: ANSWER QUESTION 1                                  │
│  ❓ "What topic/thesis are you researching?"               │
│  ✅ Type: AI agents for SMBs                                │
│  ✅ Press Enter                                             │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 9: ANSWER QUESTION 2                                  │
│  ❓ "What's your investment thesis?"                        │
│  ✅ Type: B2B AI tools with product-market fit...          │
│  ✅ Press Enter                                             │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 10: WAIT FOR PIPELINE TO RUN                          │
│  ⏳ See output:                                             │
│    [STAGE 1] SOURCING...  ✓ Found 15 startups              │
│    [STAGE 2] ANALYSIS...  ✓ Analyzed 14 startups           │
│    [STAGE 3] RECOMMENDATION... ✓ Generated 14 memos        │
│  ⏳ Takes 2-3 minutes                                       │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
┌─────────────────────────────────────────────────────────────┐
│  STEP 11: VIEW RESULTS                                      │
│  📂 dir outputs\memos\                                      │
│  ✅ See list of memo files                                  │
│  📄 notepad outputs\memos\startup_1.md                      │
│  ✅ See a professional investment memo!                     │
└─────────────────────────────────────────────────────────────┘
                           ⬇️
                      🎉 DONE! 🎉

```

---

## 🎯 TIME BREAKDOWN

| Step | Action | Time |
|------|--------|------|
| 1 | Open PowerShell | 30 sec |
| 2 | Navigate to folder | 30 sec |
| 3 | Check Python | 30 sec |
| 4 | Install packages | 2 min |
| 5 | Get API key | 1 min |
| 6 | Edit .env file | 1 min |
| 7-9 | Run pipeline + answer questions | 30 sec |
| 10 | Wait for pipeline | 2-3 min |
| 11 | View results | 1 min |
| **TOTAL** | | **~9 min** |

---

## 📄 FILES TO HELP YOU

| File | Purpose |
|------|---------|
| `COPY_PASTE_COMMANDS.md` | Just the commands (fastest) |
| `STEP_BY_STEP_RUN.md` | Detailed instructions |
| `RUN_NOW.md` | Complete guide with troubleshooting |

---

## ✅ WHAT YOU'LL GET

```
outputs/
├── memos/
│   ├── startup_1.md  ← Professional memo 1
│   ├── startup_2.md  ← Professional memo 2
│   ├── startup_3.md  ← Professional memo 3
│   └── ... (10-20 total)
├── analysis_TIMESTAMP.json
└── run_metadata.json
```

Each memo contains:
- Company name
- Recommendation (PASS / WATCH / TAKE A MEETING)
- Team analysis
- Product analysis
- Market analysis
- Risks
- Score (0-100)
- Catalysts

---

## 🚀 START NOW!

Open PowerShell and copy/paste:

```bash
cd "c:\Users\kumar\OneDrive\Desktop\AI_Augmented_Investment_Pipeline"
```

Then follow the other steps from `COPY_PASTE_COMMANDS.md`

**Go! 🚀**
