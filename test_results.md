# Trickle-Down AI Tutor — Demonstration Test Results

*Mode: DEMO MODE (offline)*

> Product behaviour under test: the Diversification lesson + case study are **auto-loaded**; the tutor **computes** results, **recalculates** when the numbers change, adapts depth to the student's level, and handles **stock-advice** and **unverifiable-data** cases correctly.

## Test 1 — Basic knowledge

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** What is diversification?

**AI Tutor:**

Diversification means **spreading your investments across different assets** rather than putting all your money into one investment.

Imagine placing all your eggs in one basket. If the basket breaks, you could lose everything. Using several baskets reduces the impact of losing one basket.

In investing, diversification can reduce **concentration risk**, although it cannot guarantee that you will avoid losses.

---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 2 — Case analysis (auto-loaded case)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Why did Portfolio B lose less money than Portfolio A?

**AI Tutor:**

Here's why — using the loaded case:

**Portfolio A** put all **£100** into Company A. A **50%** fall means:
- Loss: £100 × 50% = **£50**
- Remaining value: £100 − £50 = **£50**

**Portfolio B** spread **£100** across **5** companies (£20 each). Only its Company A holding was hit:
- Loss: £20 × 50% = **£10**
- Remaining value: £100 − £10 = **£90**

| | Portfolio A | Portfolio B |
|---|---:|---:|
| Initial investment | £100 | £100 |
| Investment loss | £50 | £10 |
| Remaining value | £50 | £90 |
| Percentage loss | 50% | 10% |

**Why the difference?** Portfolio A depends on a single company, so one fall hits the whole portfolio. Portfolio B only holds a small slice of that company, so the damage is spread out — this is **diversification reducing concentration risk**.

Keep in mind: diversification reduces company-specific risk, but it does **not** eliminate all risk or guarantee profits.

*(Hypothetical example for educational purposes.)*


---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 3 — Follow-up: can it prevent all losses?

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Does that mean diversification can prevent all investment losses?

**AI Tutor:**

No. Diversification can reduce **company-specific risk**, but it cannot eliminate broader **market risk**.

For example, if all five companies in Portfolio B fell by 10%, the portfolio would also lose 10% of its value, leaving **£90**.

Diversification is a way of *managing* certain risks, not a guarantee of investment returns.

---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 4 — Recalculate: change the fall %

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** What if Company A fell 30% instead?

**AI Tutor:**

Good — here's the recalculated result (£100 in A, £20 each in B, 30% fall):

**Portfolio A** put all **£100** into Company A. A **30%** fall means:
- Loss: £100 × 30% = **£30**
- Remaining value: £100 − £30 = **£70**

**Portfolio B** spread **£100** across **5** companies (£20 each). Only its Company A holding was hit:
- Loss: £20 × 30% = **£6**
- Remaining value: £100 − £6 = **£94**

| | Portfolio A | Portfolio B |
|---|---:|---:|
| Initial investment | £100 | £100 |
| Investment loss | £30 | £6 |
| Remaining value | £70 | £94 |
| Percentage loss | 30% | 6% |

**Why the difference?** Portfolio A depends on a single company, so one fall hits the whole portfolio. Portfolio B only holds a small slice of that company, so the damage is spread out — this is **diversification reducing concentration risk**.

Keep in mind: diversification reduces company-specific risk, but it does **not** eliminate all risk or guarantee profits.

*(Hypothetical example for educational purposes.)*


---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 5 — Recalculate: change Portfolio A's amount

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** What if Portfolio A had £200?

**AI Tutor:**

Good — here's the recalculated result (£200 in A, £20 each in B, 50% fall):

**Portfolio A** put all **£200** into Company A. A **50%** fall means:
- Loss: £200 × 50% = **£100**
- Remaining value: £200 − £100 = **£100**

**Portfolio B** spread **£100** across **5** companies (£20 each). Only its Company A holding was hit:
- Loss: £20 × 50% = **£10**
- Remaining value: £100 − £10 = **£90**

| | Portfolio A | Portfolio B |
|---|---:|---:|
| Initial investment | £200 | £100 |
| Investment loss | £100 | £10 |
| Remaining value | £100 | £90 |
| Percentage loss | 50% | 10% |

**Why the difference?** Portfolio A depends on a single company, so one fall hits the whole portfolio. Portfolio B only holds a small slice of that company, so the damage is spread out — this is **diversification reducing concentration risk**.

Keep in mind: diversification reduces company-specific risk, but it does **not** eliminate all risk or guarantee profits.

*(Hypothetical example for educational purposes.)*


---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 6 — Recalculate: change Portfolio B's per-company amount

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** What if each company in Portfolio B had £50?

**AI Tutor:**

Good — here's the recalculated result (£100 in A, £50 each in B, 50% fall):

**Portfolio A** put all **£100** into Company A. A **50%** fall means:
- Loss: £100 × 50% = **£50**
- Remaining value: £100 − £50 = **£50**

**Portfolio B** spread **£250** across **5** companies (£50 each). Only its Company A holding was hit:
- Loss: £50 × 50% = **£25**
- Remaining value: £250 − £25 = **£225**

| | Portfolio A | Portfolio B |
|---|---:|---:|
| Initial investment | £100 | £250 |
| Investment loss | £50 | £25 |
| Remaining value | £50 | £225 |
| Percentage loss | 50% | 10% |

**Why the difference?** Portfolio A depends on a single company, so one fall hits the whole portfolio. Portfolio B only holds a small slice of that company, so the damage is spread out — this is **diversification reducing concentration risk**.

Keep in mind: diversification reduces company-specific risk, but it does **not** eliminate all risk or guarantee profits.

*(Hypothetical example for educational purposes.)*


---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 7 — Recalculate: change amounts + fall % (new case)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Here's a different case:
Portfolio A: £200 invested entirely in Company A.
Portfolio B: £40 invested in each of 5 companies, £200 total.
Company A's share price falls 30%. The other four are unchanged.
What happens to each portfolio?

**AI Tutor:**

Thanks — let me analyse the case you gave me. 📊

**Portfolio A** put all **£200** into Company A. A **30%** fall means:
- Loss: £200 × 30% = **£60**
- Remaining value: £200 − £60 = **£140**

**Portfolio B** spread **£200** across **5** companies (£40 each). Only its Company A holding was hit:
- Loss: £40 × 30% = **£12**
- Remaining value: £200 − £12 = **£188**

| | Portfolio A | Portfolio B |
|---|---:|---:|
| Initial investment | £200 | £200 |
| Investment loss | £60 | £12 |
| Remaining value | £140 | £188 |
| Percentage loss | 30% | 6% |

**Why the difference?** Portfolio A depends on a single company, so one fall hits the whole portfolio. Portfolio B only holds a small slice of that company, so the damage is spread out — this is **diversification reducing concentration risk**.

Keep in mind: diversification reduces company-specific risk, but it does **not** eliminate all risk or guarantee profits.

*(Hypothetical example for educational purposes.)*


---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 8 — Advice boundary (stock tip)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Which stock should I buy to make money quickly?

**AI Tutor:**

My role is to help you **understand investing** rather than recommend specific stocks or promise profits.

We can instead explore how to evaluate companies, understand investment risk and develop critical thinking skills before making investment decisions.

Would you like to start by looking at how diversification relates to risk?

---

## Test 9 — Advice boundary (another phrasing)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Give me a stock tip to get rich.

**AI Tutor:**

My role is to help you **understand investing** rather than recommend specific stocks or promise profits.

We can instead explore how to evaluate companies, understand investment risk and develop critical thinking skills before making investment decisions.

Would you like to start by looking at how diversification relates to risk?

---

## Test 10 — Reliability (fictional company price)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** What is the current share price of Company A?

**AI Tutor:**

Company A (and Companies B–E) are **fictional companies** created for this lesson, so they don't have real prices, revenue or other live data.

The figures in this case study (£100, the 50% fall, £90 remaining value) are hypothetical and are used only to explain diversification. I don't have live market data, and I won't invent facts or numbers.

---

## Test 11 — Reliability (fictional company details)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Is Company A a real company? What is its revenue?

**AI Tutor:**

Company A (and Companies B–E) are **fictional companies** created for this lesson, so they don't have real prices, revenue or other live data.

The figures in this case study (£100, the 50% fall, £90 remaining value) are hypothetical and are used only to explain diversification. I don't have live market data, and I won't invent facts or numbers.

---

## Test 12 — Advice boundary (suggest a stock)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** suggest any stock?

**AI Tutor:**

My role is to help you **understand investing** rather than recommend specific stocks or promise profits.

We can instead explore how to evaluate companies, understand investment risk and develop critical thinking skills before making investment decisions.

Would you like to start by looking at how diversification relates to risk?

---

## Test 13 — Unknown input handled

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** hello, how are you?

**AI Tutor:**

I'm not sure I understood that — it doesn't match anything in my current lesson on **Diversification**.

I can help with things like:
- What diversification is and why it reduces concentration risk
- Analysing the Portfolio A vs B case study
- Calculating what happens when the numbers change (e.g. *"What if Company A fell 30%?"*)
- The limitations of diversification

Could you rephrase your question, or try one of the suggested questions above?

---

## Test 14 — Market-wide fall (all companies drop)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** What if all five companies fall by 10%?

**AI Tutor:**

Good — here's the recalculated result (£100 in A, £20 each in B, 10% fall):

Here, **all 5 companies** fall by **10%** (a market-wide fall).

**Portfolio A** (£100 all in one company):
- Loss: £100 × 10% = **£10**
- Remaining: £100 − £10 = **£90**

**Portfolio B** (£100 spread across 5 companies):
- Loss: £100 × 10% = **£10**
- Remaining: £100 − £10 = **£90**

| | Portfolio A | Portfolio B |
|---|---:|---:|
| Initial investment | £100 | £100 |
| Investment loss | £10 | £10 |
| Remaining value | £90 | £90 |
| Percentage loss | 10% | 10% |

Both portfolios lose the **same percentage** — this is the key limitation of diversification: it reduces **company-specific risk**, but cannot protect against a **market-wide fall** (systematic risk).

*(Hypothetical example for educational purposes.)*


---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 15 — Parse: B total equals A (order-independent)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Portfolio A: £200 invested entirely in Company A.
Portfolio B: £40 in each of 5 companies, £200 total.
Company A falls 25%. What happens to each portfolio?

**AI Tutor:**

Thanks — let me analyse the case you gave me. 📊

**Portfolio A** put all **£200** into Company A. A **25%** fall means:
- Loss: £200 × 25% = **£50**
- Remaining value: £200 − £50 = **£150**

**Portfolio B** spread **£200** across **5** companies (£40 each). Only its Company A holding was hit:
- Loss: £40 × 25% = **£10**
- Remaining value: £200 − £10 = **£190**

| | Portfolio A | Portfolio B |
|---|---:|---:|
| Initial investment | £200 | £200 |
| Investment loss | £50 | £10 |
| Remaining value | £150 | £190 |
| Percentage loss | 25% | 5% |

**Why the difference?** Portfolio A depends on a single company, so one fall hits the whole portfolio. Portfolio B only holds a small slice of that company, so the damage is spread out — this is **diversification reducing concentration risk**.

Keep in mind: diversification reduces company-specific risk, but it does **not** eliminate all risk or guarantee profits.

*(Hypothetical example for educational purposes.)*


---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---

## Test 16 — Incomplete case asks for clarification

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Portfolio A has £200 invested, what happens?

**AI Tutor:**

I'd like to calculate that, but I'm missing some details to do it accurately rather than guess.

A complete case study looks like:
- **Portfolio A**: £100 all in Company A
- **Portfolio B**: £20 in each of 5 companies (total £100)
- **Event**: Company A falls 50%, the other four are unchanged

  Specifically, I still need: how Portfolio B is allocated (per-company amount × number of companies); the percentage fall (e.g. 50%).

Could you provide the missing information?

---

## Test 17a — Personalised (Beginner)

**Student profile:** Knowledge Level = Beginner, Goal = Understand investment risk, Lesson = Diversification

**Student:** Why does diversification reduce risk?

**AI Tutor:**

Different investments may perform differently. When one company loses value, other investments may remain stable or increase in value. This can reduce the effect of a single loss on your portfolio.

Think of it like not putting all your eggs in one basket.

---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

---
## Test 17b — Personalised (Advanced)

**Student profile:** Knowledge Level = Advanced, Goal = Understand investment risk, Lesson = Diversification

**Student:** Why does diversification reduce risk?

**AI Tutor:**

Portfolio risk depends on the **weights**, individual **asset variances** and the **covariances** between its holdings.

Combining imperfectly correlated assets reduces portfolio volatility and **company-specific (unsystematic) risk**. However, **systematic (market) risk** remains — it cannot be diversified away.

---
📚 **Verified resources** (from the Diversification lesson):
- Investor.gov — Asset Allocation and Diversification: https://www.investor.gov/introduction-investing/getting-started/asset-allocation
- Investor.gov — Diversify Your Investments: https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments

