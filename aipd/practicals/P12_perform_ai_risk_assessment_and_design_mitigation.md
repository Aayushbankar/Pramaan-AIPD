# Practical 12: Perform AI risk assessment and design mitigation strategy

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO6 · **PO:** PO2, PO4, PO5, PO6

---

## Risk register (threat → severity → mitigation)

1) **Lookahead bias** (High) → T+1 fills + CPCV embargo + determinism tests. 2) **Overfitting/curve-fitting** (High) → DSR (0/133 ≥0.95 disclosed), PBO with CI, traffic-light verdict. 3) **Survivorship bias** (Medium) → disclosed limitation, exposure/alpha/beta metrics. 4) **Prompt injection** (future LLM layer, Medium) → run_id-only inputs, allow-list fields, output moderation, human approval. 5) **API key leak** (High) → env/keyring only, git-scan, rotation. 6) **AI hallucinated returns/misinformation** (High) → explainer may only restate engine JSON numbers + disclaimer, never invent. 7) **Data breach** (Low — no PII) → local-first storage. 8) **Model misuse: fake-signal marketing** (Medium) → no guaranteed-return claims policy (P11).

## Checklist

AI Risk Assessment Checklist (Unit 6.2.7) with pass/fail per row in lab file; input validation, output moderation, logging/monitoring (trial ledger doubles as audit log), human-in-loop review points marked.

## Observations

Residual risk after mitigation: Medium (statistical honesty risks can be reduced, not eliminated — stated plainly).

## Conclusion

The register is evidence-based: every High risk already has a shipped mitigation + test (73-test suite), which is exactly the CO6 outcome.

## Quiz answers

Prompt injection = malicious text hijacking model instructions. Deepfake = synthetic media impersonation. Mitigation = reduce likelihood/impact before launch.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
