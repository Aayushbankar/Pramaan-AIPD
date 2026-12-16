# Practical 11: Draft Data Protection Plan and AI Ethical Usage Policy

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO5 · **PO:** PO6, PO7, PO9

---

## Data Protection Plan

Data collected: market data (non-personal), strategy params, computed results — all local/SQLite by default. No accounts, no tracking cookies, no sale/share. Lifecycle: collect (public NSE via yfinance) → minimise (only needed symbols/dates) → store (local, SHA-256 manifest) → retain (user-deletable trials) → dispose (delete = gone). Consent: not applicable to PII since none is collected; if accounts are added, DPDP 2023 consent/access/erasure rights apply and must be built before launch. Security: env-only keys, HTTPS in hosted mode.

## AI Ethical Usage Policy

1) No financial advice, no return promises — education/research tool. 2) Show uncertainty (CI on PBO, DSR verdict) — never a bare 'buy'. 3) Disclose limitations (survivorship bias, daily bars, long-only). 4) User responsible for investment decisions; Pramaan is not SEBI-registered advice. 5) AI explainer (future) labelled as AI, human-reviewed, may err. 6) Fairness: same engine/numbers for every user (deterministic run_id).

## Observations

Policy distilled from shipped `privacy-policy.md`, `terms-of-service.md`, `SECURITY.md` (repo root) — adapted, not pasted blindly; DPDP/GDPR-style rights section added.

## Conclusion

Data-minimisation by architecture (no PII) turned the privacy plan from paperwork into a design property.

## Quiz answers

Sensitive data needs heightened protection. Minimisation = collect only what's needed. Anonymisation removes identifiability. Consent must be free, specific, informed, withdrawable (DPDP).

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
