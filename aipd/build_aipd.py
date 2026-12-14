#!/usr/bin/env python3
"""Generates AIPD practical writeups content (markdown) + diagrams for DI05016021, product = Pramaan."""
import pathlib
OUT = pathlib.Path(__file__).parent
W = OUT / "practicals"; W.mkdir(exist_ok=True)

P = {}

P[1] = ("Define AI product idea, problem statement, target users, and minimum 3 core features","CO1","PO2, PO3, PO9",[
 ("Problem statement","Retail investors in India routinely trust strategy screenshots and influencer backtests that ignore statutory costs and overfitting. A strategy that looks profitable gross can lose money net of STT/stamp duty/GST/DP charges, and a tuned strategy can be pure curve-fitting. There is no honest, India-specific tool that forces a strategy to prove itself before real money is deployed."),
 ("AI product idea","**Pramaan** — an honest backtesting product for Indian (NSE) equities: *Prove your edge before you deploy a rupee.* It is an **analytical-AI product** (deterministic event-driven simulation + statistics), deliberately not an LLM, because backtest results must be reproducible and auditable. A future GenAI explainer layer is proposed in Practical 8."),
 ("Target users","(1) Retail investors testing their own strategies, (2) diploma/engineering students learning quant finance honestly, (3) small research hobbyists. Fictional primary persona detailed in Practical 4."),
 ("Minimum 3 core features","1) **Zero-lookahead T+1 execution engine** — signal on day T fills at day T+1 open. 2) **Full Indian statutory cost stack** — STT, stamp duty, GST, exchange turnover, SEBI fee, DP charge, market impact (round trip ₹285.38 = 28.54 bps on standard_discount_2024). 3) **Overfitting verdict** — Deflated Sharpe Ratio + Combinatorial Purged CV/Probability of Backtest Overfitting, so the user sees *whether the edge is real* (133-config sweep: PBO 60.0%, 95% CI [44.4%, 73.3%]; 0 of 133 configs reach DSR ≥ 0.95)."),
 ("AI tool vs AI product","A tool (e.g. a generic calculator/LLM chat) does one generic task. A product wraps data+model+interface+feedback+trust for a specific user job — Pramaan owns the NSE data pipeline, cost model, validation statistics, UI, trial ledger and honesty report."),
 ("Observations","Existing evidence: 73/73 pytest passed; baseline SMA(20,50) on 10 NSE stocks 2019–2024, costs ON: Sharpe 0.53 (experiment_log.csv run bf3f93a2fb4a); costs OFF Sharpe is higher — the *gap itself* is the product's teaching moment (Profit Mirage)."),
 ("Conclusion","A well-scoped problem (dishonest backtests), named users, and 3 core features that map 1:1 to engine parts make Pramaan a workable AIPD product idea with real evidence, not a slide-only concept."),
 ("Quiz answers","AI product = data+model+interface+feedback solving a user problem end-to-end. AI tool = single-purpose utility. Problem statement = who suffers, what, why, measurable. Target users matter because costs/features differ by capital and skill. Core features = smallest set delivering the promised value.")])

P[2] = ("Draw conceptual AI system architecture showing Data, Model, Interface, and Feedback Loop","CO1","PO1, PO3, PO5",[
 ("Data","NSE daily OHLCV 2019_completed–2024 for 10 liquid stocks (RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK, SBIN, ITC, HINDUNILVR, LT, BHARTIARTL), SHA-256 manifest (`data/manifest.json`), seeded offline fixtures for tests."),
 ("Model","Analytical-AI core: event-driven backtest engine (T+1 fills), versioned Indian cost profiles (`cost_profiles/`), strategies (SMA, RSI, Momentum, Bollinger, Buy&Hold), analytics (Sharpe/Sortino, DSR, CPCV/PBO). Model selection rationale (Unit 1.8): deterministic statistics chosen over ML/LLM for auditability with only ~1,480 bars/stock."),
 ("Interface","FastAPI (`src/api/`: /health /strategies /universe /run /report/{run_id}) + Next.js workstation (Profit Mirage, Statutory Tollgate, Overfitting, Ledger tabs) + CLI (`pramaan`) + Streamlit fallback."),
 ("Feedback loop","Every run is stored in SQLite trial ledger with run_id = hash(strategy+params+universe+dates+cost_version). Sweep results feed DSR cross-trial variance; user reads Honesty Report and revises strategy — human-in-the-loop before any real deployment. No live trading, ever."),
 ("Observations","Diagram: see `diagrams/architecture.png`. Components are the real repo directories (src/data, src/engine+src/analytics+src/strategies, src/api+frontend, experiments/)."),
 ("Conclusion","The four-component view maps cleanly: Data (manifest-pinned NSE bars), Model (analytical engine+DSR/CPCV), Interface (API+web), Feedback (trial ledger→revised strategy), with the human explicitly in the loop."),
 ("Quiz answers","Main components: Data, Model, Interface, Feedback loop. Data quality caps model honesty. Interface is where trust is won/lost. Feedback loop turns user trials into better decisions. Human-in-the-loop = human reviews/approves consequential AI output.")])

P[3] = ("Identify and describe Data components, classify data types, and identify risks","CO1, CO5","PO2, PO4, PO6",[
 ("Data inventory","Numerical: OHLCV bars, cost-profile rates, returns. Text/categorical: symbol, sector, strategy names/params. User-profile data: **none collected** (no accounts, no PII — local-first SQLite). Generated: equity curves, trade ledger, metrics, sweep results (CSV/JSON in experiments/)."),
 ("Classification (personal/sensitive)","All market data is non-personal public data. No personal or sensitive data (DPDP categories) enters the system — the strongest privacy posture available, stated in privacy-policy.md."),
 ("Risks","Survivorship bias (only today's liquid 10 used — disclosed in report §5.5); lookahead bias (mitigated: T+1 fills, embargo in CPCV); stale/wrong cost rates (mitigated: versioned dated profiles, golden-master tests); data snooping (mitigated: DSR/PBO verdict)."),
 ("Observations","Table in lab file: component | type | personal? | risk | mitigation. Manifest SHA-256 verifies committed CSVs byte-for-byte before use."),
 ("Conclusion","Classification exposed that Pramaan's data risk is statistical (bias/overfitting), not privacy — a direct consequence of collecting no personal data."),
 ("Quiz answers","Personal data identifies a person; sensitive data (health, biometrics, financial credentials) needs extra protection under DPDP. Types here: numerical, textual, categorical. Classification drives handling rules.")])

P[4] = ("Develop User Persona, Empathy Map, and Customer Journey Map","CO2","PO2, PO3, PO8",[
 ("User Persona (fictional)","**Priya Shah, 28**, salaried, Pune. Invests ₹15k/month SIP, watches finfluencer reels. Goal: test a 'secret SMA strategy' before putting savings in. Frustration: every YouTube backtest shows 40% returns, none show costs. Tech: phone-first, laptop at weekend, low quant maths."),
 ("Empathy Map","Says: 'This strategy made 3x!' Thinks: 'Can I trust this?' Does: screenshots strategy, asks friends, nearly transfers money. Feels: excitement + fear of looking foolish/losing savings."),
 ("Customer Journey","Discover reel → finds Pramaan landing → runs strategy → **Profit Mirage** shows gross vs net (cost drag ₹12,995 example) → Statutory Tollgate itemises ₹ charges → PBO 60% verdict: 'likely overfit' → exports Honesty Report → decides to paper-trade three months. Pain points: first-run confusion (mitigated: presets + primer banner), jargon (mitigated: tooltips/plain language)."),
 ("Observations","Journey diagram: `diagrams/journey.png`. Every pain point maps to an existing UI feature (examiner presets, Methodology modal, Hindi-plain tooltips)."),
 ("Conclusion","Design-thinking artefacts turned 'retail investor' from a slogan into a testable journey; the PBO verdict is the product's trust moment."),
 ("Quiz answers","Persona = archetypal fictional user. Empathy map = says/thinks/does/feels. Journey map = stages+actions+pain points+opportunities. Pain point = friction causing drop-off."),
 ])

P[5] = ("Design AI interaction flow and basic UI wireframe","CO2","PO3, PO5, PO9",[
 ("Interaction flow","Landing → Configure (strategy combobox, hyperparameter sliders, capital ₹ pills, universe chips, broker profile) → Run (async job, progress stepper) → Results: Profit Mirage (gross vs net) → Statutory Tollgate (per-component waterfall) → Overfitting (DSR + CPCV/PBO badge) → Execution Ledger → Export Honesty Report (printable HTML). Error state: structured {error:{code,message}} — never a silent wrong answer."),
 ("Wireframes","`diagrams/wireframe.png`: Screen 1 = Configure (left rail) + Profit Mirage chart; Screen 2 = AI/verdict response (DSR/PBO traffic-light + Honesty Report button). Redrawn from shipped UI screenshots (report §3.7), labelled low-fidelity."),
 ("UX for AI systems (Unit 2.6/2.7)","Explainability: every number shows its cost component/params (XAI-lite). Uncertainty honesty: PBO shown with CI, red verdict when DSR low. Human-AI: AI (engine) computes, human decides — no auto-trading button exists."),
 ("Observations","Flow verified live: API /run returns equity curve, cost breakdown, DSR, PBO in one response; UI build 6/6 static pages."),
 ("Conclusion","Wireframe-first design kept the trust-critical verdict (not the chart) as the screen's focal point."),
 ("Quiz answers","Interaction flow = sequence of user actions + system responses. Wireframe = low-fi layout sketch. Low-fi = boxes/labels; high-fi = near-final visuals.")])

P[6] = ("Define Minimum Viable Product (MVP) features and prepare feature prioritization matrix","CO3","PO3, PO5, PO10",[
 ("MVP (as actually shipped)","Engine + CLI + Streamlit fallback + real-data experiment artifacts + GTU report. Validated value: a user can run an honest backtest offline and see cost drag + overfitting verdict."),
 ("Prioritization matrix (MoSCoW)","Must: T+1 engine, cost model, metrics, tests, experiment log. Should: FastAPI wrapper, web UI Profit Mirage, run history. Could: Tauri desktop, landing page, .deb packaging. Won't (this release): live trading, mobile app, GenAI explainer, cloud sync — each cut at a dated gate (G0–G5, .agent/02_plan.md) rather than at submission."),
 ("Justification","MoPS: Must-haves carry the thesis (honesty); Could-haves are delivery vehicles and were explicitly sacrificial if the academic deadline threatened (AGENTS.md rule 2)."),
 ("Observations","Matrix table in lab file with User Value / Effort / Business Impact scores 1–5."),
 ("Conclusion","MVP discipline is why a solo+pair student team shipped a verified product: scope cuts happened at gates, never at the deadline."),
 ("Quiz answers","MVP = smallest feature set delivering core value to learn from real users. Prioritization weighs value vs effort vs risk.")])

P[7] = ("Develop Business Model Canvas and identify AI monetization strategy","CO3","PO3, PO5, PO10",[
 ("BMC (9 blocks)","Customer segments: retail investors, students/academics, small research firms. Value proposition: *the only India-native backtester that shows you when your strategy is fooling you.* Channels: GitHub (Apache-2.0 OSS), landing page, colleges. Customer relationships: self-serve + docs/community. Revenue: Free OSS core → **Pro subscription** (hosted replay, saved trials, GenAI explainer credits), API/data add-ons BYOK. Key resources: engine, cost profiles, dataset, brand trust. Key activities: cost-rate updates each budget/regulatory change, content. Key partners: brokers' public rate cards, data vendors (future). Cost structure: hosting, data licences, support time — near-zero marginal compute."),
 ("Monetization choice","Subscription SaaS (Unit 3.4) chosen over pure API metering: retail users buy trust/outcomes, not tokens; token metering is internal cost control for the future explainer (Practical 8)."),
 ("Observations","BMC poster redrawn in `diagrams/bmc.png` from `docs/strategy/MONETIZATION_STRATEGY.md` (checked against shipped product; future items labelled as roadmap)."),
 ("Conclusion","The moat is regulatory/statistical honesty that generic global backtesters (and LLMs) don't replicate in India — monetise the updates and explainer, keep the core free."),
 ("Quiz answers","BMC = 9-block one-page business model. SaaS = hosted subscription software. Value proposition = why this product wins for this segment.")])

P[8] = ("Prepare AI integration plan including API usage, cost awareness, and security","CO3","PO2, PO5, PO7",[
 ("Current integration (real)","FastAPI REST: GET /health /strategies /universe /ready /trials /sweep, POST /run /jobs, GET /report/{run_id}. Pydantic v2 validation, {error:{code,message,details}} envelope, CORS restricted, SQLite WAL trial ledger. Verified by 73 tests + live curl this term."),
 ("Proposed AI integration (GenAI layer)","Beginner explainer: POST /explain {run_id} -> LLM reads the run JSON (metrics, cost waterfall, DSR/PBO) -> plain-language summary -> **human reviews before display** (human-in-the-loop, Unit 1.10/6.2.6). Input validation: only run_ids owned by the session; output moderation: blocklist guaranteed-return phrases, append disclaimer."),
 ("Cost awareness (tokens)","Analogue today: every backtest already meters honesty in Rs (round trip Rs 285.38 = 28.54 bps, DP Rs 13.50+GST). For the LLM layer: estimate ~1,500 input tokens/report -> paise-level cost/report; budget-capped, cached by run_id hash (same run -> same explanation, no recompute)."),
 ("Security","API keys: environment/OS keyring only, never in git, rotate on leak. BYOK model: user's own data-provider key stays local. Input validation + output moderation per Unit 6.2.1/6.2.2. Rate-limit /run and /explain."),
 ("Observations","Sequence: UI->FastAPI->Engine->(optional)->LLM explainer->human approve->user."),
 ("Conclusion","Integration is already API-first; the GenAI layer is a thin, metered, human-approved narration over trusted numbers - never a replacement for the engine."),
 ("Quiz answers","API = contract between software. API key = secret credential. Token = ~3/4 word unit of LLM billing. Cost awareness prevents surprise bills.")])

P[9] = ("Design AI-based social media campaign and generate promotional content","CO4","PO3, PO5, PO9",[
 ("Campaign","Theme: **'Screenshot/Fake backtest se paisa nahi banta — pehle Pramaan pe test karo.'** Audience: retail investors 22–40 on Instagram/LinkedIn/X. Platforms: Instagram (poster+reel), LinkedIn (carousel case study), X (one-liner + chart). Schedule: Mon myth-bust poster, Wed before/after cost-drag chart, Fri 60-sec demo clip."),
 ("Generated content (AI-assisted, human-verified)","Poster copy in `diagrams/campaign_poster.png`: 'Your strategy made 94%? After Indian costs: see the tollgate →' Caption + hashtags (#NSEIndia #Backtesting #InvestSmart) in `campaign/caption_and_schedule.md` with email draft. AI-generated text was fact-checked against experiments/ numbers; no return is promised anywhere."),
 ("Risks (Unit 4.6)","Deepfake finfluencers and fake P&L screenshots are the exact misinformation Pramaan fights; campaign explicitly teaches verification, carries 'not investment advice' disclaimer, uses no virtual influencer, discloses AI-generated visuals."),
 ("Observations","Assets produced with Canva-style layout (poster PNG) + LLM-drafted copy, human-edited. Reach goal stated as learning outcome, not vanity metric."),
 ("Conclusion","The campaign sells *scepticism*, which is on-brand and responsible — unusual for fintech marketing, and defensible in viva."),
 ("Quiz answers","Recommendation systems rank content per user. AI ads target by inferred interest. Verification matters because GenAI content is fluent even when wrong.")])

P[10] = ("Develop prototype using no-code tools and prepare demo video (2–3 minutes)","CO4","PO3, PO5, PO9, PO10",[
 ("Prototype (honest statement)","Pramaan itself is coded software; for this practical the *prototype artefact* is (a) the clickable Figma-style wireframe from Practical 5 (`diagrams/wireframe.png`, screens linked by flow arrows) and (b) the live GitHub Pages landing deployed camera-ready. The demo video screen-records the real product (stronger than a mock)."),
 ("Demo video storyboard","0:00 hook 'Why most backtests lie' → 0:30 landing/one-liner → 1:00 configure SMA(20,50), ₹1,00,000 → 1:30 Profit Mirage: costs ON vs OFF gap → 2:00 Statutory Tollgate waterfall → 2:20 PBO 60% traffic-light verdict → 2:45 export/print Honesty Report → close 'Prove your edge before you deploy a rupee.' Full storyboard: `practicals/code/` equivalent table in lab file."),
 ("Tools","OBS Studio (recording), Figma (prototype), Canva (poster/video ends). No paid tools needed per syllabus list."),
 ("Observations","Video file: record locally, keep copy with submission (`aipd/demo/pramaan_demo_2min.mp4` placeholder note — recording is a human task, script above is shot-ready). Prototype tested by a peer picking 'Run backtest' without instructions (usability check)."),
 ("Conclusion","Clickable prototype derisks UI copy; recording the real engine proves the product beyond mock-up fidelity."),
 ("Quiz answers","Prototype = testable pre-release model. No-code tools trade custom power for speed. Demo video = hooks, shows core loop, ends with verdict/CTA.")])

P[11] = ("Draft Data Protection Plan and AI Ethical Usage Policy","CO5","PO6, PO7, PO9",[
 ("Data Protection Plan","Data collected: market data (non-personal), strategy params, computed results — all local/SQLite by default. No accounts, no tracking cookies, no sale/share. Lifecycle: collect (public NSE via yfinance) → minimise (only needed symbols/dates) → store (local, SHA-256 manifest) → retain (user-deletable trials) → dispose (delete = gone). Consent: not applicable to PII since none is collected; if accounts are added, DPDP 2023 consent/access/erasure rights apply and must be built before launch. Security: env-only keys, HTTPS in hosted mode."),
 ("AI Ethical Usage Policy","1) No financial advice, no return promises — education/research tool. 2) Show uncertainty (CI on PBO, DSR verdict) — never a bare 'buy'. 3) Disclose limitations (survivorship bias, daily bars, long-only). 4) User responsible for investment decisions; Pramaan is not SEBI-registered advice. 5) AI explainer (future) labelled as AI, human-reviewed, may err. 6) Fairness: same engine/numbers for every user (deterministic run_id)."),
 ("Observations","Policy distilled from shipped `privacy-policy.md`, `terms-of-service.md`, `SECURITY.md` (repo root) — adapted, not pasted blindly; DPDP/GDPR-style rights section added."),
 ("Conclusion","Data-minimisation by architecture (no PII) turned the privacy plan from paperwork into a design property."),
 ("Quiz answers","Sensitive data needs heightened protection. Minimisation = collect only what's needed. Anonymisation removes identifiability. Consent must be free, specific, informed, withdrawable (DPDP).")])

P[12] = ("Perform AI risk assessment and design mitigation strategy","CO6","PO2, PO4, PO5, PO6",[
 ("Risk register (threat → severity → mitigation)","1) **Lookahead bias** (High) → T+1 fills + CPCV embargo + determinism tests. 2) **Overfitting/curve-fitting** (High) → DSR (0/133 ≥0.95 disclosed), PBO with CI, traffic-light verdict. 3) **Survivorship bias** (Medium) → disclosed limitation, exposure/alpha/beta metrics. 4) **Prompt injection** (future LLM layer, Medium) → run_id-only inputs, allow-list fields, output moderation, human approval. 5) **API key leak** (High) → env/keyring only, git-scan, rotation. 6) **AI hallucinated returns/misinformation** (High) → explainer may only restate engine JSON numbers + disclaimer, never invent. 7) **Data breach** (Low — no PII) → local-first storage. 8) **Model misuse: fake-signal marketing** (Medium) → no guaranteed-return claims policy (P11)."),
 ("Checklist","AI Risk Assessment Checklist (Unit 6.2.7) with pass/fail per row in lab file; input validation, output moderation, logging/monitoring (trial ledger doubles as audit log), human-in-loop review points marked."),
 ("Observations","Residual risk after mitigation: Medium (statistical honesty risks can be reduced, not eliminated — stated plainly)."),
 ("Conclusion","The register is evidence-based: every High risk already has a shipped mitigation + test (73-test suite), which is exactly the CO6 outcome."),
 ("Quiz answers","Prompt injection = malicious text hijacking model instructions. Deepfake = synthetic media impersonation. Mitigation = reduce likelihood/impact before launch.")])

for n,(title,co,po,secs) in P.items():
    lines=[f"# Practical {n}: {title}","","**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** {co} · **PO:** {po}","","---",""]
    for h,body in secs:
        lines += [f"## {h}","",body,""]
    lines += ["## References","- GTU AIPD syllabus DI05016021 (Units above)","- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`",""]
    (W/f"P{n:02d}_{title.lower().replace(' ','_').replace(',','').replace('(','').replace(')','').replace(':','').replace('/','_').replace('≥','')[:48]}.md").write_text("\n".join(lines))
print("writeups:", len(list(W.glob('*.md'))))
