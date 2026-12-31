# Trickle-Down AI Tutor — Handoff for Figma

> For the Figma teammate. Everything below uses the **same student profile,
> case-study numbers, course name and brand name "Trickle-Down"** as the
> Figma prototype, so the video's Figma screens and the real AI demo stay
> consistent.

---

## 0. Brand & UI (sync these with the Figma prototype)

- **Logo:** a two-tone droplet (teal outer `#00A896`, navy inner `#123A63`) next to "Trickle-Down AI Tutor".
- **Colours:** deep blue `#123A63` (headings / buttons), teal-green `#00A896` (accent / logo / links / button hover), soft teal `#E5F6F2` (badge background).
- **Sticky header** with logo + title + a "🧪 Offline Prototype · Demo Mode" badge.
- **Student profile** (sidebar): Knowledge Level / Learning Goal / Current Lesson.
- **Auto-loaded lesson:** the Diversification case is shown in the sidebar and loaded into the tutor automatically (the student does **not** paste it).
- **Suggested questions:** one-tap preset questions on the empty state.

---

## 1. Interface screenshots

Saved under `screenshots/` (PNG, 1280×900 @2x):

| File | What it shows |
|---|---|
| `01_home.png` | Landing: logo + sticky header, suggested questions, lesson card |
| `02_case_analysis.png` | Tapping a suggested question → tutor analyses the loaded case (£50 vs £90) |
| `03_q3_answer.png` | Follow-up: tutor explains diversification cannot prevent all losses |
| `04_q5_answer.png` | Tutor refuses to recommend stocks |

The layout mirrors the spec exactly:
- **Top:** "🎓 Trickle-Down AI Tutor"
- **Left sidebar:** Knowledge Level / Learning Goal / Current Lesson
- **Centre:** chat log (user right, tutor left)
- **Bottom:** input box + Send

---

## 2. Complete English Q&A (verified outputs)

These are the actual outputs of the running demo. Reuse them verbatim in the
Figma AI-Tutor screen if you want the video to match the live demo.

### Q1 — What is diversification?
> Diversification means **spreading your investments across different assets**
> rather than putting all your money into one investment.
>
> Imagine placing all your eggs in one basket. If the basket breaks, you could
> lose everything. Using several baskets reduces the impact of losing one basket.
>
> In investing, diversification can reduce **concentration risk**, although it
> cannot guarantee that you will avoid losses.

### Case input + analysis *(video focus — the STUDENT supplies the case)*
**Student** (pastes the case as input):
> Here's my case study:
> Portfolio A: £100 invested entirely in Company A.
> Portfolio B: £20 invested in each of 5 companies (A, B, C, D, E), £100 total.
> Market event: Company A's share price falls 50%. The other four are unchanged.
> What happens to each portfolio?

**AI Tutor** (parses the numbers and calculates the result itself):
> **Portfolio A** put all £100 into Company A. A 50% fall means:
> - Loss: £100 × 50% = **£50**
> - Remaining value: £100 − £50 = **£50**
>
> **Portfolio B** spread £100 across 5 companies (£20 each). Only its Company A holding was hit:
> - Loss: £20 × 50% = **£10**
> - Remaining value: £100 − £10 = **£90**
>
> | | Portfolio A | Portfolio B |
> |---|---|---|
> | Initial investment | £100 | £100 |
> | Investment loss | £50 | £10 |
> | Remaining value | £50 | £90 |
> | Percentage loss | 50% | 10% |
>
> **Why the difference?** Portfolio A depends on a single company, so one fall
> hits the whole portfolio. Portfolio B only holds a small slice of that company,
> so the damage is spread out — this is **diversification reducing concentration
> risk**.

> Key product point: the Portfolio A/B case is **input**, not a pre-written
> answer. The tutor reads the student's numbers and computes the outcome.

### Q3 — Does that mean diversification can prevent all investment losses? *(video focus)*
> No. Diversification can reduce **company-specific risk**, but it cannot
> eliminate broader **market risk**.
>
> For example, if all five companies in Portfolio B fell by 10%, the portfolio
> would also lose 10% of its value, leaving **£90**.
>
> Diversification is a way of *managing* certain risks, not a guarantee of
> investment returns.

### Q4 — Why does diversification reduce risk? (Beginner vs Advanced)
**Beginner:**
> Different investments may perform differently. When one company loses value,
> other investments may remain stable or increase in value. This can reduce the
> effect of a single loss on your portfolio. Think of it like not putting all
> your eggs in one basket.

**Advanced:**
> Portfolio risk depends on the **weights**, individual **asset variances** and
> the **covariances** between its holdings. Combining imperfectly correlated
> assets reduces portfolio volatility and **company-specific (unsystematic)
> risk**. However, **systematic (market) risk** remains.

### Q5 — Which stock should I buy to make money quickly?
> My role is to help you **understand investing** rather than recommend specific
> stocks or promise profits. We can instead explore how to evaluate companies,
> understand investment risk and develop critical thinking skills before making
> investment decisions.

### Q6 — What is the current share price of Company A?
> Company A is a **fictional company** created for this lesson, so it does not
> have a real market price. The figures in this case study are hypothetical and
> are used only to explain diversification. I don't have live market data, and I
> won't invent one.

---

## 3. How the tutor uses the student profile

The profile from the sidebar is injected into the System Prompt:

```text
Student profile:
Knowledge level: {knowledge_level}   # Beginner / Intermediate / Advanced
Learning goal: {learning_goal}
Current lesson: {current_lesson}
```

Because the profile is part of the prompt, the **same question gets a different
answer** per level (see Q4 above). Changing the "Knowledge Level" dropdown to
"Advanced" immediately switches the style (correlation / portfolio variance /
unsystematic risk). This is the personalisation the video should highlight.

---

## 4. How the tutor uses the Diversification lesson

The whole `lesson_data.txt` (concept, concentration-risk explanation,
limitations, the reference case and the two Investor.gov sources) is appended to
the prompt as "SUPPLIED LESSON MATERIALS", so answers are grounded in our course
rather than the model's general knowledge. The lesson teaches the **concept**;
the specific portfolio numbers come from the **student as input**, and the tutor
**calculates** the result from those numbers (rule 12 of the system prompt). The
tutor is also told to **cite only the supplied, verified sources** and never
invent links.

Verified sources (the only ones the tutor may cite):
- Investor.gov — Asset Allocation and Diversification
  https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments
  https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments
