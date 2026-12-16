# Practical 2: Draw conceptual AI system architecture showing Data, Model, Interface, and Feedback Loop

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO1 · **PO:** PO1, PO3, PO5

---

## Data

NSE daily OHLCV 2019_completed–2024 for 10 liquid stocks (RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK, SBIN, ITC, HINDUNILVR, LT, BHARTIARTL), SHA-256 manifest (`data/manifest.json`), seeded offline fixtures for tests.

## Model

Analytical-AI core: event-driven backtest engine (T+1 fills), versioned Indian cost profiles (`cost_profiles/`), strategies (SMA, RSI, Momentum, Bollinger, Buy&Hold), analytics (Sharpe/Sortino, DSR, CPCV/PBO). Model selection rationale (Unit 1.8): deterministic statistics chosen over ML/LLM for auditability with only ~1,480 bars/stock.

## Interface

FastAPI (`src/api/`: /health /strategies /universe /run /report/{run_id}) + Next.js workstation (Profit Mirage, Statutory Tollgate, Overfitting, Ledger tabs) + CLI (`pramaan`) + Streamlit fallback.

## Feedback loop

Every run is stored in SQLite trial ledger with run_id = hash(strategy+params+universe+dates+cost_version). Sweep results feed DSR cross-trial variance; user reads Honesty Report and revises strategy — human-in-the-loop before any real deployment. No live trading, ever.

## Observations

Diagram: see `diagrams/architecture.png`. Components are the real repo directories (src/data, src/engine+src/analytics+src/strategies, src/api+frontend, experiments/).

## Conclusion

The four-component view maps cleanly: Data (manifest-pinned NSE bars), Model (analytical engine+DSR/CPCV), Interface (API+web), Feedback (trial ledger→revised strategy), with the human explicitly in the loop.

## Quiz answers

Main components: Data, Model, Interface, Feedback loop. Data quality caps model honesty. Interface is where trust is won/lost. Feedback loop turns user trials into better decisions. Human-in-the-loop = human reviews/approves consequential AI output.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
