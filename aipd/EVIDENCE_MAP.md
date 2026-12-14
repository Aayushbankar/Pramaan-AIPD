# Evidence map — where every AIPD claim lives in this repo
| Claim | Evidence path |
|---|---|
| 73 tests pass | `pytest -q` → 73 passed (run after any change) |
| API endpoints | `src/api/main.py`, `tests/test_api.py` |
| Cost model ₹285.38 round trip | `src/engine/cost_model.py`, `cost_profiles/standard_discount_2024.json`, `tests/test_cost_model.py` |
| PBO 60.0% [44.4,73.3], 133 configs | `experiments/sweep_summary.json`, `experiments/sweep_results.csv` |
| Baseline Sharpe 0.53 | `experiments/experiment_log.csv` run bf3f93a2fb4a |
| Privacy/no-PII, terms | `privacy-policy.md`, `terms-of-service.md`, `SECURITY.md` |
| UI screens | `frontend/src/`, screenshots in `docs/Pramaan_Report.pdf` §3.7 |
| Monetization strategy | `docs/strategy/MONETIZATION_STRATEGY.md` |
| Risk/limitations | `docs/Pramaan_Report.pdf` §5.5, `.agent/01_verification_ledger.md` |
