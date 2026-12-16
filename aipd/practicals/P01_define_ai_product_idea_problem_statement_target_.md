# Practical 1: Define AI product idea, problem statement, target users, and minimum 3 core features

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO1 · **PO:** PO2, PO3, PO9

---

## Problem statement

Retail investors in India routinely trust strategy screenshots and influencer backtests that ignore statutory costs and overfitting. A strategy that looks profitable gross can lose money net of STT/stamp duty/GST/DP charges, and a tuned strategy can be pure curve-fitting. There is no honest, India-specific tool that forces a strategy to prove itself before real money is deployed.

## AI product idea

**Pramaan** — an honest backtesting product for Indian (NSE) equities: *Prove your edge before you deploy a rupee.* It is an **analytical-AI product** (deterministic event-driven simulation + statistics), deliberately not an LLM, because backtest results must be reproducible and auditable. A future GenAI explainer layer is proposed in Practical 8.

## Target users

(1) Retail investors testing their own strategies, (2) diploma/engineering students learning quant finance honestly, (3) small research hobbyists. Fictional primary persona detailed in Practical 4.

## Minimum 3 core features

1) **Zero-lookahead T+1 execution engine** — signal on day T fills at day T+1 open. 2) **Full Indian statutory cost stack** — STT, stamp duty, GST, exchange turnover, SEBI fee, DP charge, market impact (round trip ₹285.38 = 28.54 bps on standard_discount_2024). 3) **Overfitting verdict** — Deflated Sharpe Ratio + Combinatorial Purged CV/Probability of Backtest Overfitting, so the user sees *whether the edge is real* (133-config sweep: PBO 60.0%, 95% CI [44.4%, 73.3%]; 0 of 133 configs reach DSR ≥ 0.95).

## AI tool vs AI product

A tool (e.g. a generic calculator/LLM chat) does one generic task. A product wraps data+model+interface+feedback+trust for a specific user job — Pramaan owns the NSE data pipeline, cost model, validation statistics, UI, trial ledger and honesty report.

## Observations

Existing evidence: 73/73 pytest passed; baseline SMA(20,50) on 10 NSE stocks 2019–2024, costs ON: Sharpe 0.53 (experiment_log.csv run bf3f93a2fb4a); costs OFF Sharpe is higher — the *gap itself* is the product's teaching moment (Profit Mirage).

## Conclusion

A well-scoped problem (dishonest backtests), named users, and 3 core features that map 1:1 to engine parts make Pramaan a workable AIPD product idea with real evidence, not a slide-only concept.

## Quiz answers

AI product = data+model+interface+feedback solving a user problem end-to-end. AI tool = single-purpose utility. Problem statement = who suffers, what, why, measurable. Target users matter because costs/features differ by capital and skill. Core features = smallest set delivering the promised value.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
