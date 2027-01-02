"""Trickle-Down AI Tutor — Streamlit demo UI.

Run:
    streamlit run app.py

Set OPENAI_API_KEY (and optionally OPENAI_MODEL / OPENAI_BASE_URL) to enable
live GPT responses. Without a key the app runs in DEMO MODE with a
deterministic, safe answer engine, so it is fully demoable offline.
API configuration lives in the README, not in the UI.
"""

from __future__ import annotations

import base64
import sys
from pathlib import Path

import streamlit as st

# Allow `streamlit run app.py` from any cwd to find tutor.py.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tutor  # noqa: E402


st.set_page_config(page_title="Trickle-Down AI Tutor", page_icon="💧", layout="centered")

SUGGESTED = [
    "What is diversification?",
    "Why did Portfolio B lose less than Portfolio A?",
    "Does diversification prevent all losses?",
    "What if Company A fell 30% instead?",
    "Why does diversification reduce risk?",
]


# --------------------------------------------------------------------------- #
# Theme + logo + sticky header
# --------------------------------------------------------------------------- #
# Load the logo (transparent-background PNG, transparent padding cropped out).
_logo_path = Path(__file__).resolve().parent / "final logo cropped.png"
_logo_src = ""
if _logo_path.exists():
    _logo_src = "data:image/png;base64," + base64.b64encode(_logo_path.read_bytes()).decode()

st.markdown(
    (
        """
    <style>
      :root {
        --tt-navy: #092A40;   /* deep navy (from logo) */
        --tt-teal: #027A69;   /* teal-green (from logo) */
        --tt-orange: #FC8E35; /* orange accent (from logo) */
        --tt-teal-soft: #E3F2EE;
      }
      .block-container {padding-top: 1rem; max-width: 780px;}

      /* Header: logo featured prominently, centred at the top */
      .tt-header {
        text-align: center; padding: 1.2rem 0 0.8rem 0;
        border-bottom: 2px solid var(--tt-teal); margin-bottom: 0.7rem;
      }
      .tt-logo-img {width: 140px; height: auto; object-fit: contain; display: block; margin: 0 auto 0.5rem;}
      .tt-logo-text {font-size: 1.6rem; font-weight: 800; color: var(--tt-navy); line-height: 1.15;}
      .tt-logo-text .accent {color: var(--tt-teal);}
      .tt-sub {color: #5b6b63; font-size: 0.9rem; margin-top: 0.15rem;}
      .tt-badge {
        display: inline-block; margin-top: 0.5rem;
        background: var(--tt-teal-soft); color: var(--tt-navy);
        border: 1px solid #bfe3d9; border-radius: 999px;
        padding: 0.22rem 0.75rem; font-size: 0.72rem; font-weight: 600;
      }

      /* Sidebar */
      [data-testid="stSidebar"] {min-width: 300px; max-width: 330px;}
      [data-testid="stSidebar"] .block-container {padding-top: 1.1rem;}
      .tt-side-title {color: var(--tt-navy); font-weight: 700; margin-bottom: 0.3rem;}
      .tt-lesson {
        background: #f7faf9; border: 1px solid #e6e9e7; border-left: 3px solid var(--tt-teal);
        border-radius: 8px; padding: 0.5rem 0.7rem; font-size: 0.82rem; color: #1f2d3d;
        line-height: 1.55;
      }
      .tt-lesson .hint {color: #5b6b63; font-size: 0.76rem;}

      /* Suggested questions + buttons */
      .tt-suggest-label {color: #5b6b63; font-size: 0.8rem; margin-bottom: 0.25rem; font-weight: 600;}
      [data-testid="stButton"] button {
        border: 1px solid var(--tt-teal); color: var(--tt-navy);
        background: #ffffff; border-radius: 999px; font-size: 0.82rem; line-height: 1.3;
        transition: background .15s, color .15s; white-space: normal; height: auto;
      }
      [data-testid="stButton"] button:hover {
        background: var(--tt-teal); color: #ffffff; border-color: var(--tt-teal);
      }

      /* Wrap long answers, no horizontal overflow */
      [data-testid="stChatMessage"], .stMarkdown {overflow-wrap: anywhere;}
      .stMarkdown table {width: 100%;}

      /* Hide Streamlit's default chrome (toolbar, menu, footer) */
      [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer {display: none !important;}
    </style>

    <div class="tt-header">
      <img class="tt-logo-img" src="__LOGO__" alt="Trickle-Down logo">
      <div class="tt-logo-text">Trickle-Down <span class="accent">AI Tutor</span></div>
      <div class="tt-sub">A personalised investment-knowledge tutor</div>
      <span class="tt-badge">🧪 Offline Prototype · Demo Mode</span>
    </div>
    """
    ).replace("__LOGO__", _logo_src),
    unsafe_allow_html=True,
)


# --------------------------------------------------------------------------- #
# Sidebar — Student profile + auto-loaded lesson context
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.markdown('<div class="tt-side-title">👤 Student Profile</div>', unsafe_allow_html=True)
    knowledge_level = st.selectbox("Knowledge Level", tutor.KNOWLEDGE_LEVELS, index=0)
    learning_goal = st.selectbox("Learning Goal", tutor.LEARNING_GOALS, index=1)
    current_lesson = st.selectbox("Current Lesson", tutor.LESSONS, index=0)

    st.divider()
    st.markdown('<div class="tt-side-title">📚 Current Lesson (auto-loaded)</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="tt-lesson">'
        f'<b>Diversification</b> — case loaded automatically:<br>'
        f'{tutor.CASE_SUMMARY.replace(chr(10), "<br>")}<br><br>'
        f'<span class="hint">The tutor already has this context — just ask a question. '
        f'You can also change the numbers to see it recalculate.</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.divider()
    if st.button("🧹 Clear conversation", use_container_width=True):
        st.session_state.turns = []


profile = {
    "knowledge_level": knowledge_level,
    "learning_goal": learning_goal,
    "current_lesson": current_lesson,
}

# When the profile changes, start a fresh conversation for the "new student".
profile_key = (knowledge_level, learning_goal, current_lesson)
if "profile_key" not in st.session_state or st.session_state.profile_key != profile_key:
    st.session_state.turns = []
    st.session_state.profile_key = profile_key

if "turns" not in st.session_state:
    st.session_state.turns = []  # list of {"user": str, "assistant": str}


# --------------------------------------------------------------------------- #
# Suggested questions (empty state)
# --------------------------------------------------------------------------- #
if not st.session_state.turns:
    st.markdown(
        "👋 Welcome! I'm your Trickle-Down AI Tutor. The **Diversification** lesson "
        "and its case study are already loaded, so just ask — or tap a suggestion below."
    )
    st.markdown('<div class="tt-suggest-label">✨ Suggested questions</div>', unsafe_allow_html=True)
    for i in range(0, len(SUGGESTED), 2):
        c1, c2 = st.columns(2)
        if c1.button(SUGGESTED[i], use_container_width=True, key=f"sug{i}"):
            st.session_state._pending = SUGGESTED[i]
        if i + 1 < len(SUGGESTED):
            if c2.button(SUGGESTED[i + 1], use_container_width=True, key=f"sug{i+1}"):
                st.session_state._pending = SUGGESTED[i + 1]


# --------------------------------------------------------------------------- #
# Chat log
# --------------------------------------------------------------------------- #
for turn in st.session_state.turns:
    with st.chat_message("user"):
        st.markdown(turn["user"])
    with st.chat_message("assistant"):
        st.markdown(turn["assistant"])


# --------------------------------------------------------------------------- #
# Input + Send
# --------------------------------------------------------------------------- #
prompt = st.chat_input("Ask about diversification…")
if st.session_state.get("_pending"):
    prompt = st.session_state.pop("_pending")

if prompt:
    history = st.session_state.turns  # prior turns, oldest first

    st.session_state.turns.append({"user": prompt, "assistant": ""})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            reply = tutor.answer(profile, history, prompt)
        st.markdown(reply)

    st.session_state.turns[-1]["assistant"] = reply
