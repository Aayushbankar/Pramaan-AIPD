# Practical 8: Prepare AI integration plan including API usage, cost awareness, and security

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO3 · **PO:** PO2, PO5, PO7

---

## Current integration (real)

FastAPI REST: GET /health /strategies /universe /ready /trials /sweep, POST /run /jobs, GET /report/{run_id}. Pydantic v2 validation, {error:{code,message,details}} envelope, CORS restricted, SQLite WAL trial ledger. Verified by 73 tests + live curl this term.

## Proposed AI integration (GenAI layer)

Beginner explainer: POST /explain {run_id} -> LLM reads the run JSON (metrics, cost waterfall, DSR/PBO) -> plain-language summary -> **human reviews before display** (human-in-the-loop, Unit 1.10/6.2.6). Input validation: only run_ids owned by the session; output moderation: blocklist guaranteed-return phrases, append disclaimer.

## Cost awareness (tokens)

Analogue today: every backtest already meters honesty in Rs (round trip Rs 285.38 = 28.54 bps, DP Rs 13.50+GST). For the LLM layer: estimate ~1,500 input tokens/report -> paise-level cost/report; budget-capped, cached by run_id hash (same run -> same explanation, no recompute).

## Security

API keys: environment/OS keyring only, never in git, rotate on leak. BYOK model: user's own data-provider key stays local. Input validation + output moderation per Unit 6.2.1/6.2.2. Rate-limit /run and /explain.

## Observations

Sequence: UI->FastAPI->Engine->(optional)->LLM explainer->human approve->user.

## Conclusion

Integration is already API-first; the GenAI layer is a thin, metered, human-approved narration over trusted numbers - never a replacement for the engine.

## Quiz answers

API = contract between software. API key = secret credential. Token = ~3/4 word unit of LLM billing. Cost awareness prevents surprise bills.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
