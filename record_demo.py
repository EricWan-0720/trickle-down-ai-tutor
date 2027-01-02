"""Drive the running Streamlit app with Playwright to (a) capture PNG screenshots
of the full demonstration tour and (b) record a 1920×1080 (16:9) screen-recording.

Product flow captured:
  * default £100 case analysis (auto-loaded, one-tap suggested question)
  * follow-up question
  * recalculation when the numbers change
  * personalised explanation (Beginner, then Advanced)

Usage (run from the venv that has playwright + streamlit):
    python record_demo.py --screenshots
    python record_demo.py --video
    python record_demo.py --all

Requires:  pip install playwright && python -m playwright install chromium
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHOTS_DIR = HERE / "screenshots"
VIDEO_DIR = HERE / ".video"
VIDEO_OUT = HERE / "demo_video.webm"
APP_URL = "http://localhost:8501"

CHAT_INPUT = '[data-testid="stChatInputTextArea"]'
CASE_QUESTION = "Why did Portfolio B lose less than Portfolio A?"
FOLLOW_UP = "Does that mean diversification can prevent all investment losses?"
REDUCE_RISK = "Why does diversification reduce risk?"

W, H = 1920, 1080  # 16:9


def ensure_server() -> None:
    """Start `streamlit run app.py` in the background if port 8501 is not up."""
    for _ in range(30):
        try:
            urllib.request.urlopen(APP_URL, timeout=1)
            print("Server already running.")
            return
        except Exception:
            time.sleep(1)
    print("Starting Streamlit server…")
    subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "app.py",
         "--server.headless", "true", "--server.port", "8501"],
        cwd=str(HERE),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(60):
        try:
            urllib.request.urlopen(APP_URL, timeout=1)
            print("Server up.")
            return
        except Exception:
            time.sleep(1)
    raise RuntimeError("Streamlit server did not start.")


def fill_input(page, text: str) -> None:
    page.wait_for_selector(CHAT_INPUT, timeout=30000)
    page.fill(CHAT_INPUT, text)


def submit(page) -> None:
    page.press(CHAT_INPUT, "Enter")


def click_suggestion(page, text: str) -> None:
    page.get_by_text(text).first.click()


def set_level(page, level: str) -> None:
    """Switch the Knowledge Level selectbox (first selectbox in the sidebar)."""
    page.locator('[data-testid="stSelectbox"]').first.click()
    page.get_by_role("option", name=level).click()
    page.wait_for_selector(CHAT_INPUT, timeout=30000)


def wait_for_text(page, text: str, timeout: int = 30000) -> None:
    page.get_by_text(text).first.wait_for(state="visible", timeout=timeout)


def new_page(record_video: bool = False):
    from playwright.sync_api import sync_playwright

    p = sync_playwright().start()
    browser = p.chromium.launch(headless=True)
    if record_video:
        VIDEO_DIR.mkdir(exist_ok=True)
        context = browser.new_context(
            viewport={"width": W, "height": H},
            device_scale_factor=1,
            record_video_dir=str(VIDEO_DIR),
            record_video_size={"width": W, "height": H},
        )
    else:
        context = browser.new_context(
            viewport={"width": W, "height": H}, device_scale_factor=1
        )
    page = context.new_page()
    return p, browser, context, page


def capture_screenshots() -> None:
    SHOTS_DIR.mkdir(exist_ok=True)
    ensure_server()
    p, browser, context, page = new_page(record_video=False)
    try:
        page.goto(APP_URL, wait_until="networkidle")
        page.wait_for_selector(CHAT_INPUT, timeout=30000)
        time.sleep(1.5)
        page.screenshot(path=str(SHOTS_DIR / "01_home.png"))

        click_suggestion(page, CASE_QUESTION)
        wait_for_text(page, "concentration risk")
        time.sleep(1.0)
        page.screenshot(path=str(SHOTS_DIR / "02_case_analysis.png"))

        fill_input(page, FOLLOW_UP)
        submit(page)
        wait_for_text(page, "company-specific risk")
        time.sleep(0.8)
        page.screenshot(path=str(SHOTS_DIR / "03_followup.png"))

        fill_input(page, "What if Company A fell 30% instead?")
        submit(page)
        wait_for_text(page, "£94")
        time.sleep(0.8)
        page.screenshot(path=str(SHOTS_DIR / "04_recalc.png"))

        print(f"Screenshots written to {SHOTS_DIR}")
    finally:
        context.close()
        browser.close()
        p.stop()


def record_video() -> None:
    ensure_server()
    p, browser, context, page = new_page(record_video=True)
    try:
        page.goto(APP_URL, wait_until="networkidle")
        page.wait_for_selector(CHAT_INPUT, timeout=30000)
        time.sleep(2.5)  # landing + logo + suggested questions

        # 1) Default £100 case (auto-loaded)
        click_suggestion(page, CASE_QUESTION)
        wait_for_text(page, "concentration risk")
        time.sleep(5.5)  # hold on the £50 vs £90 analysis table

        # 2) Follow-up (continuous questioning)
        fill_input(page, FOLLOW_UP)
        time.sleep(1.0)
        submit(page)
        wait_for_text(page, "company-specific risk")
        time.sleep(4.0)

        # 3) Recalculate when numbers change
        fill_input(page, "What if Company A fell 30% instead?")
        time.sleep(1.0)
        submit(page)
        wait_for_text(page, "£94")
        time.sleep(4.0)

        # 4) Personalised explanation — Beginner
        fill_input(page, REDUCE_RISK)
        time.sleep(1.0)
        submit(page)
        wait_for_text(page, "eggs in one basket")
        time.sleep(3.5)

        # 5) Personalised explanation — Advanced (switch level)
        set_level(page, "Advanced")
        time.sleep(1.0)
        fill_input(page, REDUCE_RISK)
        time.sleep(1.0)
        submit(page)
        wait_for_text(page, "covariances")
        time.sleep(4.0)

        time.sleep(2.0)  # clean final hold
    finally:
        context.close()  # flushes the video
        browser.close()
        p.stop()

    videos = sorted(VIDEO_DIR.glob("*.webm"))
    if not videos:
        print("No video produced.")
        return
    shutil.move(str(videos[-1]), str(VIDEO_OUT))
    print(f"Video written to {VIDEO_OUT}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--screenshots", action="store_true")
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()

    if args.screenshots or args.all:
        capture_screenshots()
    if args.video or args.all:
        record_video()
