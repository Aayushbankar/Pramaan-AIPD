# Practical 6: Define Minimum Viable Product (MVP) features and prepare feature prioritization matrix

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO3 · **PO:** PO3, PO5, PO10

---

## MVP (as actually shipped)

Engine + CLI + Streamlit fallback + real-data experiment artifacts + GTU report. Validated value: a user can run an honest backtest offline and see cost drag + overfitting verdict.

## Prioritization matrix (MoSCoW)

Must: T+1 engine, cost model, metrics, tests, experiment log. Should: FastAPI wrapper, web UI Profit Mirage, run history. Could: Tauri desktop, landing page, .deb packaging. Won't (this release): live trading, mobile app, GenAI explainer, cloud sync — each cut at a dated gate (G0–G5, .agent/02_plan.md) rather than at submission.

## Justification

MoPS: Must-haves carry the thesis (honesty); Could-haves are delivery vehicles and were explicitly sacrificial if the academic deadline threatened (AGENTS.md rule 2).

## Observations

Matrix table in lab file with User Value / Effort / Business Impact scores 1–5.

## Conclusion

MVP discipline is why a solo+pair student team shipped a verified product: scope cuts happened at gates, never at the deadline.

## Quiz answers

MVP = smallest feature set delivering core value to learn from real users. Prioritization weighs value vs effort vs risk.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
