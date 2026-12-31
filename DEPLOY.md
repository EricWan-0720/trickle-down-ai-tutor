# Deploy the Trickle-Down AI Tutor (free, permanent public URL)

The demo runs perfectly on **Streamlit Community Cloud** (free tier). Once
deployed, anyone can open it from a permanent URL — no local machine, no tunnel,
no API key needed (it runs in Demo Mode).

## Prerequisites (one-time, ~5 minutes)
- A free **GitHub** account: https://github.com/signup
- (The Streamlit account uses your GitHub login.)

## Step 1 — Push the code to GitHub
1. Create a new **public** repository on GitHub, e.g. `trickle-down-ai-tutor`
   (do NOT tick "Add a README" — keep it empty).
2. On your Mac, in Terminal:
   ```bash
   cd /Users/Admin1/Desktop/💰/trickle-down-ai-tutor
   git init
   git add app.py tutor.py tests.py record_demo.py \
           system_prompt.txt lesson_data.txt requirements.txt README.md \
           "final logo cropped.png" .streamlit
   git commit -m "Trickle-Down AI Tutor demo"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/trickle-down-ai-tutor.git
   git push -u origin main
   ```
   (Git will ask you to sign in — use a GitHub Personal Access Token as the
   password, or the GitHub CLI.)

## Step 2 — Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io (or https://streamlit.io/cloud) and
   **Sign in with GitHub**.
2. Click **"New app"**.
3. Fill in:
   - **Repository:** `<YOUR_USERNAME>/trickle-down-ai-tutor`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Click **Deploy**.

In ~1–2 minutes you get a permanent URL like:
```
https://<your-username>-trickle-down-ai-tutor.streamlit.app
```

## Notes
- The app runs in **Demo Mode** (offline answer engine) — no API key required.
- To later enable live GPT answers, add the secret `OPENAI_API_KEY` under
  **App → Settings → Secrets** on the Streamlit Cloud dashboard.
- `logo.png`, `logo_clean.png` and `final logo.png` are the raw logo sources;
  the app only needs `final logo cropped.png` (the transparent, cropped one),
  which is why only that file is added above.
