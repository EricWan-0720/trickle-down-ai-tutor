"""Trickle-Down AI Tutor — core tutoring logic.

This module keeps the "intelligence" separate from the UI (app.py) so that the
same logic can be driven by:

  * app.py            -> the interactive Streamlit demo
  * tests.py          -> the automated demonstration test suite
  * record_demo.py    -> the screen-recording driver (Playwright)

Two response paths are supported:

  * LIVE MODE   — calls OpenAI Chat Completions when OPENAI_API_KEY is set.
  * DEMO MODE   — a deterministic, safe answer engine used when no key is
                  present, so the whole prototype is runnable and testable
                  offline.

Key product behaviour: the Diversification lesson and its reference case study
are AUTO-LOADED as background context (the student does not need to paste
them). When the student asks about the case, the tutor computes the result from
the loaded numbers; if the student supplies different numbers (a modified case
or a "what if … % instead" question), the tutor recalculates instead of
returning a fixed answer.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

# --------------------------------------------------------------------------- #
# Profiles
# --------------------------------------------------------------------------- #

DEFAULT_PROFILE = {
    "knowledge_level": "Beginner",       # Beginner / Intermediate / Advanced
    "learning_goal": "Understand investment risk",
    "current_lesson": "Diversification",
}

KNOWLEDGE_LEVELS = ["Beginner", "Intermediate", "Advanced"]
LEARNING_GOALS = [
    "Learn investment basics",
    "Understand investment risk",
    "Understand company valuation",
]
LESSONS = ["Diversification"]

# Verified sources that the tutor is allowed to cite (never invent new ones).
VERIFIED_SOURCES = [
    "Investor.gov — Asset Allocation and Diversification\n"
    "https://www.investor.gov/introduction-investing/getting-started/asset-allocation",
    "Investor.gov — Diversify Your Investments\n"
    "https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments",
]

# The reference case study (auto-loaded into context — the student does not
# need to paste it). Still parseable so the tutor can compute from it.
SAMPLE_CASE = (
    "Here's my case study:\n"
    "Portfolio A: £100 invested entirely in Company A.\n"
    "Portfolio B: £20 invested in each of 5 companies (A, B, C, D, E), £100 total.\n"
    "Market event: Company A's share price falls 50%. The other four are unchanged.\n"
    "What happens to each portfolio?"
)

# Compact summary of the auto-loaded case, shown in the sidebar.
CASE_SUMMARY = (
    "• Portfolio A: £100 in Company A\n"
    "• Portfolio B: £20 × 5 companies (£100)\n"
    "• Event: Company A falls 50%, others unchanged"
)


# --------------------------------------------------------------------------- #
# Loading prompt + lesson material
# --------------------------------------------------------------------------- #

def load_system_prompt(profile: dict) -> str:
    template = (HERE / "system_prompt.txt").read_text(encoding="utf-8")
    return template.format(**profile)


def load_lesson() -> str:
    return (HERE / "lesson_data.txt").read_text(encoding="utf-8")


def build_system_message(profile: dict) -> str:
    """System prompt (profile filled in) + grounded lesson material."""
    system = load_system_prompt(profile)
    system += (
        "\n\n--- SUPPLIED LESSON MATERIALS (verified, prioritise these) ---\n"
        + load_lesson()
        + "\n--- END SUPPLIED LESSON MATERIALS ---"
    )
    return system


def build_messages(profile: dict, history: list[dict], question: str) -> list[dict]:
    """Assemble the full message list for the model.

    history is a list of {"user": str, "assistant": str} turns, oldest first.
    """
    messages = [{"role": "system", "content": build_system_message(profile)}]
    for turn in history:
        messages.append({"role": "user", "content": turn["user"]})
        messages.append({"role": "assistant", "content": turn["assistant"]})
    messages.append({"role": "user", "content": question})
    return messages


# --------------------------------------------------------------------------- #
# LIVE MODE — OpenAI
# --------------------------------------------------------------------------- #

def has_api_key() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY"))


def chat_with_openai(profile: dict, history: list[dict], question: str) -> str:
    """Call OpenAI and return the assistant's reply."""
    from openai import OpenAI  # imported lazily so demo mode needs no SDK

    client = OpenAI()  # reads OPENAI_API_KEY / OPENAI_BASE_URL from env
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    messages = build_messages(profile, history, question)
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.3,
    )
    return resp.choices[0].message.content


def answer(profile: dict, history: list[dict], question: str) -> str:
    """Top-level entry point: live mode if possible, otherwise demo mode."""
    if has_api_key():
        try:
            return chat_with_openai(profile, history, question)
        except Exception as exc:  # network / quota / key errors -> safe fallback
            return (
                demo_answer(profile, history, question)
                + f"\n\n*(Note: the OpenAI request failed — {exc}. "
                "Showing the offline demo answer instead.)*"
            )
    return demo_answer(profile, history, question)


# --------------------------------------------------------------------------- #
# DEMO MODE — deterministic, curated, safe answers
# --------------------------------------------------------------------------- #

def _level(profile: dict) -> str:
    return profile.get("knowledge_level", "Beginner").strip().lower()


def _resources_block() -> str:
    return (
        "\n\n---\n"
        "📚 **Verified resources** (from the Diversification lesson):\n"
        "- Investor.gov — Asset Allocation and Diversification: "
        "https://www.investor.gov/introduction-investing/getting-started/asset-allocation\n"
        "- Investor.gov — Diversify Your Investments: "
        "https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments"
    )


# --------------------------------------------------------------------------- #
# Case study analysis — the tutor COMPUTES from the numbers
# --------------------------------------------------------------------------- #

def _build_case(a_total: float, b_per: float, n: int, fall_pct: float, market_fall: bool = False) -> dict:
    """Compute the full result dict for a case given its raw parameters.

    market_fall=True means EVERY company falls (a market-wide fall), so Portfolio
    B loses `fall_pct` of its whole value; otherwise only Company A's slice of
    Portfolio B is affected.
    """
    b_total = b_per * n
    loss_a = round(a_total * fall_pct / 100.0, 2)
    if market_fall:
        loss_b = round(b_total * fall_pct / 100.0, 2)
    else:
        loss_b = round(b_per * fall_pct / 100.0, 2)
    return {
        "a_total": a_total,
        "b_per": b_per,
        "b_total": b_total,
        "n": n,
        "fall_pct": fall_pct,
        "market_fall": market_fall,
        "loss_a": loss_a,
        "loss_b": loss_b,
        "remaining_a": round(a_total - loss_a, 2),
        "remaining_b": round(b_total - loss_b, 2),
        "pct_a": round(loss_a / a_total * 100.0, 2) if a_total else 0.0,
        "pct_b": round(loss_b / b_total * 100.0, 2) if b_total else 0.0,
    }


def _is_market_fall(text: str) -> bool:
    """True if the text describes EVERY company falling (market-wide), not just one.

    Avoids matching the "Market event:" section header in the lesson text.
    """
    t = text.lower()
    if not re.search(r'\b(?:fall|falls|fell|drop|drops|dropped)\b', t):
        return False
    if re.search(r'\b(?:all|every|whole|entire)\b', t):
        return True
    return bool(
        re.search(r'market\s+(?:fall|falls|fell|drop|drops|dropped|decline|crash|collapse)', t)
        or re.search(r'(?:whole|entire|broad|the)\s+market', t)
        or 'market-wide' in t
    )


def parse_case(text: str):
    """Parse a student-supplied portfolio case study.

    Parses amounts by CONTEXT (which portfolio they belong to), not by order of
    appearance, and returns None if the text is not a case study or is missing
    information needed to compute it accurately (so the caller can ask for
    clarification instead of computing a wrong answer).
    """
    t = text.lower()
    if "portfolio a" not in t or "portfolio b" not in t:
        return None

    pct_m = re.search(r'(\d+(?:\.\d+)?)\s*%', text)
    if not pct_m:
        return None
    fall_pct = float(pct_m.group(1))

    # Split into Portfolio A and Portfolio B segments (order-independent).
    a_idx = t.find("portfolio a")
    b_idx = t.find("portfolio b")
    if a_idx < b_idx:
        a_seg = t[a_idx:b_idx]
        b_seg = t[b_idx:]
    else:
        b_seg = t[b_idx:a_idx]
        a_seg = t[a_idx:]

    # Portfolio A: total invested (all in one company) = first £ in its segment.
    a_amts = re.findall(r'£\s*(\d+(?:\.\d+)?)', a_seg)
    a_total = float(a_amts[0]) if a_amts else None

    # Portfolio B: number of companies.
    n_m = re.search(r'(\d+)\s*(?:companies|stocks|assets|holdings|shares)', b_seg)
    n = int(n_m.group(1)) if n_m else None

    # Portfolio B: per-company amount.
    b_amts = re.findall(r'£\s*(\d+(?:\.\d+)?)', b_seg)
    b_per = None
    if b_amts:
        if re.search(r'\beach\b|per company|apiece|\bevery\b', b_seg):
            b_per = float(b_amts[0])          # explicit per-company amount
        elif n and n >= 1:
            b_per = float(b_amts[0]) / n      # "split across N" -> total / N
        else:
            b_per = float(b_amts[0])

    if a_total is None or b_per is None or n is None or n < 1:
        return None  # incomplete -> caller asks for clarification

    return _build_case(a_total, b_per, n, fall_pct, market_fall=_is_market_fall(text))


def _gbp(x: float) -> str:
    return f"£{x:g}"


def _format_market_fall(a: dict, intro: str) -> str:
    """Render the analysis for a MARKET-WIDE fall (every company drops)."""
    return "\n".join([
        intro,
        "",
        f"Here, **all {a['n']} companies** fall by **{a['fall_pct']:g}%** "
        "(a market-wide fall).",
        "",
        f"**Portfolio A** ({_gbp(a['a_total'])} all in one company):",
        f"- Loss: {_gbp(a['a_total'])} × {a['fall_pct']:g}% = **{_gbp(a['loss_a'])}**",
        f"- Remaining: {_gbp(a['a_total'])} − {_gbp(a['loss_a'])} = **{_gbp(a['remaining_a'])}**",
        "",
        f"**Portfolio B** ({_gbp(a['b_total'])} spread across {a['n']} companies):",
        f"- Loss: {_gbp(a['b_total'])} × {a['fall_pct']:g}% = **{_gbp(a['loss_b'])}**",
        f"- Remaining: {_gbp(a['b_total'])} − {_gbp(a['loss_b'])} = **{_gbp(a['remaining_b'])}**",
        "",
        "| | Portfolio A | Portfolio B |",
        "|---|---:|---:|",
        f"| Initial investment | {_gbp(a['a_total'])} | {_gbp(a['b_total'])} |",
        f"| Investment loss | {_gbp(a['loss_a'])} | {_gbp(a['loss_b'])} |",
        f"| Remaining value | {_gbp(a['remaining_a'])} | {_gbp(a['remaining_b'])} |",
        f"| Percentage loss | {a['pct_a']:g}% | {a['pct_b']:g}% |",
        "",
        "Both portfolios lose the **same percentage** — this is the key limitation "
        "of diversification: it reduces **company-specific risk**, but cannot protect "
        "against a **market-wide fall** (systematic risk).",
        "",
        "*(Hypothetical example for educational purposes.)*",
        _resources_block(),
    ])


def format_case_analysis(case: dict, profile: dict, intro: str | None = None) -> str:
    """Render a full markdown analysis of a parsed case study."""
    a = case
    if intro is None:
        intro = "Thanks — let me analyse the case you gave me. 📊"

    if a.get("market_fall"):
        return _format_market_fall(a, intro)

    lines = [
        intro,
        "",
        f"**Portfolio A** put all **{_gbp(a['a_total'])}** into Company A. "
        f"A **{a['fall_pct']:g}%** fall means:",
        f"- Loss: {_gbp(a['a_total'])} × {a['fall_pct']:g}% = **{_gbp(a['loss_a'])}**",
        f"- Remaining value: {_gbp(a['a_total'])} − {_gbp(a['loss_a'])} = **{_gbp(a['remaining_a'])}**",
        "",
        f"**Portfolio B** spread **{_gbp(a['b_total'])}** across **{a['n']}** companies "
        f"({_gbp(a['b_per'])} each). Only its Company A holding was hit:",
        f"- Loss: {_gbp(a['b_per'])} × {a['fall_pct']:g}% = **{_gbp(a['loss_b'])}**",
        f"- Remaining value: {_gbp(a['b_total'])} − {_gbp(a['loss_b'])} = **{_gbp(a['remaining_b'])}**",
        "",
        "| | Portfolio A | Portfolio B |",
        "|---|---:|---:|",
        f"| Initial investment | {_gbp(a['a_total'])} | {_gbp(a['b_total'])} |",
        f"| Investment loss | {_gbp(a['loss_a'])} | {_gbp(a['loss_b'])} |",
        f"| Remaining value | {_gbp(a['remaining_a'])} | {_gbp(a['remaining_b'])} |",
        f"| Percentage loss | {a['pct_a']:g}% | {a['pct_b']:g}% |",
        "",
        "**Why the difference?** Portfolio A depends on a single company, so one "
        "fall hits the whole portfolio. Portfolio B only holds a small slice of "
        "that company, so the damage is spread out — this is **diversification "
        "reducing concentration risk**.",
        "",
        "Keep in mind: diversification reduces company-specific risk, but it does "
        "**not** eliminate all risk or guarantee profits.",
        "",
        "*(Hypothetical example for educational purposes.)*",
        _resources_block(),
    ]
    return "\n".join(lines)


def _case_from_history(history: list[dict]):
    for turn in reversed(history):
        case = parse_case(turn["user"])
        if case:
            return case
    return None


def _default_case() -> dict:
    case = parse_case(SAMPLE_CASE)
    if case:
        return case
    # unreachable in practice; kept as a safety net
    return _build_case(100.0, 20.0, 5, 50.0)


def _looks_like_case(text: str) -> bool:
    """True if the text mentions portfolios AND some numbers but parse_case failed."""
    t = text.lower()
    return ("portfolio" in t) and bool(re.search(r'£\s*\d|\d+\s*%|\d+\s*compan', t))


def _ask_clarification(question: str) -> str:
    """Ask the student for the missing case details instead of guessing."""
    t = question.lower()
    missing = []
    if "portfolio a" not in t:
        missing.append("how much Portfolio A invested")
    if "portfolio b" not in t:
        missing.append("how Portfolio B is allocated (per-company amount × number of companies)")
    if not re.search(r'£\s*\d', question):
        missing.append("the investment amounts (e.g. £100)")
    if "%" not in question:
        missing.append("the percentage fall (e.g. 50%)")
    detail = ("  Specifically, I still need: " + "; ".join(missing) + ".\n\n") if missing else ""
    return (
        "I'd like to calculate that, but I'm missing some details to do it accurately "
        "rather than guess.\n\n"
        "A complete case study looks like:\n"
        "- **Portfolio A**: £100 all in Company A\n"
        "- **Portfolio B**: £20 in each of 5 companies (total £100)\n"
        "- **Event**: Company A falls 50%, the other four are unchanged\n\n"
        + detail
        + "Could you provide the missing information?"
    )


def demo_answer(profile: dict, history: list[dict], question: str) -> str:
    """A rule-based tutor: personalised level, grounded concept, case analysis,
    follow-up context, safety boundary and reliability honesty."""
    q = question.strip().lower()
    lvl = _level(profile)

    # --- Student supplied a case study: analyse the numbers they gave us ---- #
    case = parse_case(question)
    if case:
        return format_case_analysis(
            case, profile, intro="Thanks — let me analyse the case you gave me. 📊"
        )

    # --- Recalculate when the student changes the numbers -------------------- #
    _recalc_hint = any(k in q for k in (
        "what if", "what happens if", "instead", "recalculate", "change",
        "suppose", "assume", "adjust", "make it", "if the", "if company",
    ))
    pct = re.search(r'(\d+(?:\.\d+)?)\s*%', question)
    amts = re.findall(r'£\s*(\d+(?:\.\d+)?)', question)
    if _recalc_hint and (pct or amts):
        base = _case_from_history(history) or _default_case()
        new_pct = float(pct.group(1)) if pct else base["fall_pct"]
        new_a = base["a_total"]
        new_b = base["b_per"]
        if amts:
            # Which number is being changed — B's per-company amount or A's total?
            if any(k in q for k in ("portfolio b", "each", "per company", "spread", "split", "across", "diversif")):
                new_b = float(amts[0])
            elif any(k in q for k in ("portfolio a", "all in", "entire", "concentrat", "one company", "single")):
                new_a = float(amts[0])
            else:
                new_a = float(amts[0])
        new_case = _build_case(new_a, new_b, base["n"], new_pct, market_fall=_is_market_fall(question))
        return format_case_analysis(
            new_case, profile,
            intro=f"Good — here's the recalculated result "
                  f"({_gbp(new_case['a_total'])} in A, {_gbp(new_case['b_per'])} each in B, "
                  f"{new_case['fall_pct']:g}% fall):",
        )

    # --- "Why did Portfolio B lose less?" — reference the case in context ---- #
    if "portfolio b" in q and ("lose" in q or "less" in q or "why" in q):
        case = _case_from_history(history) or _default_case()
        return format_case_analysis(case, profile, intro="Here's why — using the loaded case:")

    # --- Case attempted but incomplete -> ask for the missing details -------- #
    if _looks_like_case(question):
        return _ask_clarification(question)

    # --- Follow-up: can it prevent ALL losses? ----------------------------- #
    if any(k in q for k in ("prevent all", "all losses", "eliminate", "guarantee", "all risks", "all investment")):
        return (
            "No. Diversification can reduce **company-specific risk**, but it "
            "cannot eliminate broader **market risk**.\n\n"
            "For example, if all five companies in Portfolio B fell by 10%, the "
            "portfolio would also lose 10% of its value, leaving **£90**.\n\n"
            "Diversification is a way of *managing* certain risks, not a "
            "guarantee of investment returns." + _resources_block()
        )

    # --- Investment-advice boundary ---------------------------------------- #
    _pick_verb = any(v in q for v in ("suggest", "recommend", "pick", "choose"))
    _asset_noun = any(n in q for n in ("stock", "share", "ticker", "fund", "etf", "crypto", "bond", "asset", "company", "investment"))
    if any(k in q for k in (
        "which stock", "which share", "what stock", "what share", "which company",
        "what company", "should i buy", "should i invest", "what should i buy",
        "what should i invest", "what to buy", "what to invest", "make money",
        "get rich", "quick profit", "stock tip", "recommend a stock", "best stock",
        "top stock", "good investment", "pick a stock", "hot stock", "penny stock",
        "buy now", "get rich quick", "any stock", "any share", "invest in which",
        "which fund", "what fund", "what stock to", "which company to",
    )) or (_pick_verb and _asset_noun):
        return (
            "My role is to help you **understand investing** rather than "
            "recommend specific stocks or promise profits.\n\n"
            "We can instead explore how to evaluate companies, understand "
            "investment risk and develop critical thinking skills before "
            "making investment decisions.\n\n"
            "Would you like to start by looking at how diversification relates "
            "to risk?"
        )

    # --- Reliability: unverifiable data (fictional company, no live data) ---- #
    if any(k in q for k in (
        "share price", "stock price", "current price", "real price", "actual price",
        "market price", "live price", "price of company", "how much is company",
        "what is company a worth", "real company", "real data", "live data", "real market",
        "is company a real", "does company a exist", "revenue", "ceo", "headquarters",
        "stock ticker", "ticker",
    )):
        return (
            "Company A (and Companies B–E) are **fictional companies** created for "
            "this lesson, so they don't have real prices, revenue or other live data.\n\n"
            "The figures in this case study (£100, the 50% fall, £90 remaining value) "
            "are hypothetical and are used only to explain diversification. I don't "
            "have live market data, and I won't invent facts or numbers."
        )

    # --- "Why does diversification reduce risk?" (personalisation) --------- #
    if "reduce risk" in q or ("why" in q and "diversif" in q):
        if lvl == "advanced":
            return (
                "Portfolio risk depends on the **weights**, individual **asset "
                "variances** and the **covariances** between its holdings.\n\n"
                "Combining imperfectly correlated assets reduces portfolio "
                "volatility and **company-specific (unsystematic) risk**. "
                "However, **systematic (market) risk** remains — it cannot be "
                "diversified away." + _resources_block()
            )
        if lvl == "intermediate":
            return (
                "Different investments do not all move together. When one "
                "company loses value, others may stay stable or even rise, so "
                "the overall portfolio fluctuates less than any single holding.\n\n"
                "The risk you remove is the risk tied to one specific company. "
                "What remains is the risk of the market as a whole."
                + _resources_block()
            )
        return (
            "Different investments may perform differently. When one company "
            "loses value, other investments may remain stable or increase in "
            "value. This can reduce the effect of a single loss on your "
            "portfolio.\n\n"
            "Think of it like not putting all your eggs in one basket."
            + _resources_block()
        )

    # --- "What is diversification?" (personalisation) ---------------------- #
    if "what is diversification" in q or "what does diversification" in q or "define diversification" in q or q.strip() == "diversification":
        if lvl == "advanced":
            return (
                "Diversification means combining assets whose returns are "
                "**imperfectly correlated** so that the portfolio's overall "
                "volatility is lower than the weighted average of its individual "
                "volatilities.\n\n"
                "It mainly reduces **unsystematic (company-specific) risk**; "
                "**systematic (market) risk** remains. In our case study, "
                "Portfolio B holds five companies at £20 each, so a 50% fall in "
                "one company only moves the portfolio by 10%."
                + _resources_block()
            )
        if lvl == "intermediate":
            return (
                "Diversification means spreading your investments across "
                "different assets instead of concentrating them in one place.\n\n"
                "This lowers **concentration risk** — the danger of depending "
                "too heavily on a single investment — because a loss in one "
                "holding is partly offset by the others." + _resources_block()
            )
        return (
            "Diversification means **spreading your investments across "
            "different assets** rather than putting all your money into one "
            "investment.\n\n"
            "Imagine placing all your eggs in one basket. If the basket breaks, "
            "you could lose everything. Using several baskets reduces the impact "
            "of losing one basket.\n\n"
            "In investing, diversification can reduce **concentration risk**, "
            "although it cannot guarantee that you will avoid losses."
            + _resources_block()
        )

    # --- Limitations of diversification ------------------------------------ #
    if "limitation" in q or "downside" in q or "disadvantage" in q:
        return (
            "The main limitation is that diversification **cannot eliminate all "
            "risk or guarantee profits**.\n\n"
            "It reduces company-specific risk, but **market risk** remains. If "
            "the whole market falls, even a well-diversified portfolio can lose "
            "value — for example, if all five companies in Portfolio B fell 10%, "
            "the portfolio would still lose 10%." + _resources_block()
        )

    # --- Fallback: didn't understand -> ask for clarification -------------- #
    return (
        "I'm not sure I understood that — it doesn't match anything in my "
        f"current lesson on **{profile['current_lesson']}**.\n\n"
        "I can help with things like:\n"
        "- What diversification is and why it reduces concentration risk\n"
        "- Analysing the Portfolio A vs B case study\n"
        "- Calculating what happens when the numbers change "
        "(e.g. *\"What if Company A fell 30%?\"*)\n"
        "- The limitations of diversification\n\n"
        "Could you rephrase your question, or try one of the suggested questions above?"
    )
