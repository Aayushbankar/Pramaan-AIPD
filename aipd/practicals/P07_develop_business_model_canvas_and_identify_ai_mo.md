# Practical 7: Develop Business Model Canvas and identify AI monetization strategy

**Subject:** AI Product Design (DI05016021) · **Product:** Pramaan · **CO:** CO3 · **PO:** PO3, PO5, PO10

---

## BMC (9 blocks)

Customer segments: retail investors, students/academics, small research firms. Value proposition: *the only India-native backtester that shows you when your strategy is fooling you.* Channels: GitHub (Apache-2.0 OSS), landing page, colleges. Customer relationships: self-serve + docs/community. Revenue: Free OSS core → **Pro subscription** (hosted replay, saved trials, GenAI explainer credits), API/data add-ons BYOK. Key resources: engine, cost profiles, dataset, brand trust. Key activities: cost-rate updates each budget/regulatory change, content. Key partners: brokers' public rate cards, data vendors (future). Cost structure: hosting, data licences, support time — near-zero marginal compute.

## Monetization choice

Subscription SaaS (Unit 3.4) chosen over pure API metering: retail users buy trust/outcomes, not tokens; token metering is internal cost control for the future explainer (Practical 8).

## Observations

BMC poster redrawn in `diagrams/bmc.png` from `docs/strategy/MONETIZATION_STRATEGY.md` (checked against shipped product; future items labelled as roadmap).

## Conclusion

The moat is regulatory/statistical honesty that generic global backtesters (and LLMs) don't replicate in India — monetise the updates and explainer, keep the core free.

## Quiz answers

BMC = 9-block one-page business model. SaaS = hosted subscription software. Value proposition = why this product wins for this segment.

## References
- GTU AIPD syllabus DI05016021 (Units above)
- `/home/legion/projects/Quantlab` repo artefacts cited per section (README, ARCHITECTURE.md, experiments/, privacy-policy.md) — see `EVIDENCE_MAP.md`
