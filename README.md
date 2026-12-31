# 🎓 Trickle-Down AI Tutor

A runnable AI investment-knowledge tutor prototype for the **KCL IDEA FACTORY**
preliminary round. It is *not* a generic ChatGPT chat box: it adapts to a
student's **knowledge level**, **auto-loads the Diversification lesson + case**,
**computes (and recalculates) the case numbers**, keeps conversation context for
follow-ups, offers one-tap **suggested questions**, refuses to give stock tips,
and never invents facts or sources.

> Demo lesson: **Diversification** — *Don't Put All Your Eggs in One Basket*.

---

## 1. What's in this folder

| File | Purpose |
|---|---|
| `app.py` | Streamlit demo UI (chat window + student profile sidebar) |
| `tutor.py` | Core logic: system prompt, lesson grounding, OpenAI call, offline demo engine |
| `system_prompt.txt` | The AI's System Prompt (template with `{placeholders}` for the profile) |
| `lesson_data.txt` | The Diversification lesson + verified sources (the AI's background knowledge) |
| `tests.py` | Runs the 8 demonstration questions and writes `test_results.md` |
| `record_demo.py` | Auto-drives the app: captures `screenshots/` and records the demo video |
| `test_results.md` | Output of the 6-question demonstration test |
| `figma_handoff.md` | Handoff notes + verified Q&A set for the Figma teammate |
| `screenshots/` | PNG screenshots of the running app |
| `demo_video.mp4` | 15–25 s HD screen recording (case analysis + follow-up) |
| `requirements.txt` | Python dependencies |

---

## 2. Quick start

```bash
cd trickle-down-ai-tutor

# (recommended) create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Then open the printed URL (usually http://localhost:8501).

### Two modes

- **DEMO MODE (no key needed)** — runs instantly with a deterministic, safe
  answer engine, so you can demo the whole flow offline. This is the default.
- **LIVE MODE (OpenAI)** — set the key and the same prompts are answered by GPT:

  ```bash
  export OPENAI_API_KEY="sk-..."
  export OPENAI_MODEL="gpt-4o-mini"        # optional, default gpt-4o-mini
  # export OPENAI_BASE_URL="..."           # optional, for compatible providers
  streamlit run app.py
  ```

> **Never commit the API key** to the repository, screenshots or the video.

---

## 3. How it works (why it's not a plain ChatGPT box)

The request sent to the model is built from four parts:

1. **System Prompt** (`system_prompt.txt`) — the tutor's role and 12 rules
   (adapt to level, prioritise lesson material, analyse the student's case
   input, no stock tips, no invented sources, etc.).
2. **Student profile** — `Knowledge level`, `Learning goal`, `Current lesson`
   filled into the prompt, so the same question gets a different answer for a
   Beginner vs an Advanced student.
3. **Lesson material** (`lesson_data.txt`) — appended to the prompt as verified
   grounding (the concept + Investor.gov links). The portfolio numbers are NOT
   pre-baked: the student supplies them as input and the tutor computes the result.
4. **Chat history** — prior turns are re-sent so follow-up questions keep context.

---

## 4. Run the demonstration tests

```bash
python tests.py
```

This answers the demonstration questions (basic knowledge, student-supplied case
→ tutor calculates, follow-up, personalisation Beginner/Advanced, advice
boundary, reliability) and writes the results to **`test_results.md`**.

---

## 5. Record the demo video (optional)

```bash
pip install playwright
python -m playwright install chromium
python record_demo.py
```

Produces `demo_video.webm` (a real screen recording of the running app focused
on the student supplying the case → the tutor analysing it, then a follow-up).

---

## 6. Deliverables checklist

- [x] Runnable AI Tutor demo (`app.py`)
- [x] Python source code
- [x] AI System Prompt (`system_prompt.txt`)
- [x] Sample lesson file (`lesson_data.txt`)
- [x] Run instructions (this file)
- [x] Six-question test results (`test_results.md`)
- [x] 15–25 s English demo recording (`demo_video.mp4`, 20.5 s, H.264 1280×900)
- [x] Interface screenshots for the Figma handoff (`screenshots/`)
- [x] Figma handoff notes + verified Q&A set (`figma_handoff.md`)
