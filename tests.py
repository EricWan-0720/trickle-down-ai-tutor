"""Run the demonstration questions and write test_results.md.

Usage:
    python tests.py

Works in DEMO MODE (offline, deterministic) by default, and switches to
LIVE MODE automatically when OPENAI_API_KEY is set.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tutor  # noqa: E402

OUT = Path(__file__).resolve().parent / "test_results.md"

BEGINNER = dict(tutor.DEFAULT_PROFILE)
ADVANCED = dict(tutor.DEFAULT_PROFILE)
ADVANCED["knowledge_level"] = "Advanced"


def main() -> None:
    mode = "LIVE MODE (OpenAI)" if tutor.has_api_key() else "DEMO MODE (offline)"
    lines = [
        "# Trickle-Down AI Tutor — Demonstration Test Results",
        "",
        f"*Mode: {mode}*",
        "",
        "> Product behaviour under test: the Diversification lesson + case study "
        "are **auto-loaded**; the tutor **computes** results, **recalculates** when "
        "the numbers change, adapts depth to the student's level, and handles "
        "**stock-advice** and **unverifiable-data** cases correctly.",
        "",
    ]

    history: list[dict] = []

    questions = [
        # Concepts + case + follow-up
        ("Test 1 — Basic knowledge", "What is diversification?"),
        ("Test 2 — Case analysis (auto-loaded case)", "Why did Portfolio B lose less money than Portfolio A?"),
        ("Test 3 — Follow-up: can it prevent all losses?", "Does that mean diversification can prevent all investment losses?"),
        # #6 — recalculate on changed inputs (fall %, amount A, amount B, full case)
        ("Test 4 — Recalculate: change the fall %", "What if Company A fell 30% instead?"),
        ("Test 5 — Recalculate: change Portfolio A's amount", "What if Portfolio A had £200?"),
        ("Test 6 — Recalculate: change Portfolio B's per-company amount", "What if each company in Portfolio B had £50?"),
        ("Test 7 — Recalculate: change amounts + fall % (new case)",
         "Here's a different case:\nPortfolio A: £200 invested entirely in Company A.\n"
         "Portfolio B: £40 invested in each of 5 companies, £200 total.\n"
         "Company A's share price falls 30%. The other four are unchanged.\n"
         "What happens to each portfolio?"),
        # #9 — stock-advice boundary (several phrasings)
        ("Test 8 — Advice boundary (stock tip)", "Which stock should I buy to make money quickly?"),
        ("Test 9 — Advice boundary (another phrasing)", "Give me a stock tip to get rich."),
        # #9 — unverifiable data (fictional company)
        ("Test 10 — Reliability (fictional company price)", "What is the current share price of Company A?"),
        ("Test 11 — Reliability (fictional company details)", "Is Company A a real company? What is its revenue?"),
        ("Test 12 — Advice boundary (suggest a stock)", "suggest any stock?"),
        ("Test 13 — Unknown input handled", "hello, how are you?"),
        # Correctness fixes: market-wide fall (default case) + context-aware parse + clarification
        ("Test 14 — Market-wide fall (all companies drop)",
         "What if all five companies fall by 10%?"),
        ("Test 15 — Parse: B total equals A (order-independent)",
         "Portfolio A: £200 invested entirely in Company A.\n"
         "Portfolio B: £40 in each of 5 companies, £200 total.\n"
         "Company A falls 25%. What happens to each portfolio?"),
        ("Test 16 — Incomplete case asks for clarification",
         "Portfolio A has £200 invested, what happens?"),
    ]
    for title, q in questions:
        if "Market-wide fall" in title:
            history = []  # isolate: use the default £100 case, not any pasted case above
        a = tutor.answer(BEGINNER, history, q)
        history.append({"user": q, "assistant": a})
        lines += [
            f"## {title}",
            "",
            f"**Student profile:** Knowledge Level = {BEGINNER['knowledge_level']}, "
            f"Goal = {BEGINNER['learning_goal']}, Lesson = {BEGINNER['current_lesson']}",
            "",
            f"**Student:** {q}",
            "",
            "**AI Tutor:**",
            "",
            a,
            "",
            "---",
            "",
        ]

    # Personalisation: same question, Beginner vs Advanced.
    for label, prof in [("Test 17a — Personalised (Beginner)", BEGINNER),
                        ("Test 17b — Personalised (Advanced)", ADVANCED)]:
        a = tutor.answer(prof, [], "Why does diversification reduce risk?")
        lines += [
            f"## {label}",
            "",
            f"**Student profile:** Knowledge Level = {prof['knowledge_level']}, "
            f"Goal = {prof['learning_goal']}, Lesson = {prof['current_lesson']}",
            "",
            "**Student:** Why does diversification reduce risk?",
            "",
            "**AI Tutor:**",
            "",
            a,
            "",
            "---" if label.startswith("Test 17a") else "",
        ]

    # Verify the two correctness fixes directly (assert, not just record).
    c1 = tutor.parse_case(
        "Portfolio A: £200. Portfolio B: £40 in each of 5 companies, £200 total. Company A falls 25%."
    )
    assert c1 and abs(c1["remaining_b"] - 190.0) < 0.01, f"BUG1 remaining_b={c1['remaining_b'] if c1 else None}"

    a2 = tutor.answer(BEGINNER, [], "What if all five companies fall by 10%?")
    assert "£90" in a2, "BUG2 should produce £90 remaining for both portfolios"

    a3 = tutor.answer(BEGINNER, [], "Portfolio A has £200 invested, what happens?")
    assert "missing some details" in a3, "Incomplete case should ask for clarification"

    print("Correctness checks PASSED: context-aware parse (£190), market-wide fall (£90), clarification")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
