# Practical 3: Identify and describe Data components, classify data types, and identify risks

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO1, CO5 · **PO:** PO2, PO4, PO6

---

## Data inventory

Numerical: OHLCV bars, cost-profile rates, returns. Text/categorical: symbol, sector, strategy names/params. User-profile data: **none collected** (no accounts, no PII — local-first SQLite). Generated: equity curves, trade ledger, metrics, sweep results (CSV/JSON in experiments/).

## Classification (personal/sensitive)

All market data is non-personal public data. No personal or sensitive data (DPDP categories) enters the system — the strongest privacy posture available, stated in privacy-policy.md.

## Risks

Survivorship bias (only today's liquid 10 used — disclosed in report §5.5); lookahead bias (mitigated: T+1 fills, embargo in CPCV); stale/wrong cost rates (mitigated: versioned dated profiles, golden-master tests); data snooping (mitigated: DSR/PBO verdict).

## Observations

Table in lab file: component | type | personal? | risk | mitigation. Manifest SHA-256 verifies committed CSVs byte-for-byte before use.

## Conclusion

Classification exposed that Pramaan's data risk is statistical (bias/overfitting), not privacy — a direct consequence of collecting no personal data.

## Quiz answers

Personal data identifies a person; sensitive data (health, biometrics, financial credentials) needs extra protection under DPDP. Types here: numerical, textual, categorical. Classification drives handling rules.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
