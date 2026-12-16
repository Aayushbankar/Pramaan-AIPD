# Practical 5: Design AI interaction flow and basic UI wireframe

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO2 · **PO:** PO3, PO5, PO9

---

## Interaction flow

Landing → Configure (strategy combobox, hyperparameter sliders, capital ₹ pills, universe chips, broker profile) → Run (async job, progress stepper) → Results: Profit Mirage (gross vs net) → Statutory Tollgate (per-component waterfall) → Overfitting (DSR + CPCV/PBO badge) → Execution Ledger → Export Honesty Report (printable HTML). Error state: structured {error:{code,message}} — never a silent wrong answer.

## Wireframes

`diagrams/wireframe.png`: Screen 1 = Configure (left rail) + Profit Mirage chart; Screen 2 = AI/verdict response (DSR/PBO traffic-light + Honesty Report button). Redrawn from shipped UI screenshots (report §3.7), labelled low-fidelity.

## UX for AI systems (Unit 2.6/2.7)

Explainability: every number shows its cost component/params (XAI-lite). Uncertainty honesty: PBO shown with CI, red verdict when DSR low. Human-AI: AI (engine) computes, human decides — no auto-trading button exists.

## Observations

Flow verified live: API /run returns equity curve, cost breakdown, DSR, PBO in one response; UI build 6/6 static pages.

## Conclusion

Wireframe-first design kept the trust-critical verdict (not the chart) as the screen's focal point.

## Quiz answers

Interaction flow = sequence of user actions + system responses. Wireframe = low-fi layout sketch. Low-fi = boxes/labels; high-fi = near-final visuals.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
