# Small retail (HomeNest Retail): notes

**Built by:** Linh Nghi (BA) · **Role:** transfer domain B
**Source:** synthetic. Fictional company; no client material.

**Scenario (Linh, 20 Dec 2026):** HomeNest Retail, a Brisbane homewares business: three stores (Paddington, New Farm, Carindale) plus an online store, ~25 staff. In scope: manage inventory; manage sales transactions; process returns and refunds; manage suppliers and purchasing; replenish stock across stores; manage staff rostering. Out of scope: payroll, marketing campaigns, financial reporting beyond operational sales information. People: owner, operations manager, store managers, sales assistants, inventory coordinator, purchasing officer, suppliers, customers. Systems: Shopify, Square POS, Xero, Excel, Deputy.

**Deliberate test features in problem.md** (the engine should handle these, not copy them blindly):
- Conflicting refund approval limit for store managers ($100 vs $200), unresolved in the brief.
- Repeated points in different words (online stock wrong; transfers going missing).
- An off-topic item (Instagram giveaway) that must not become a requirement.

## 1. Acceptance rules (write and commit BEFORE the gold standard)

Written on: 20 Dec 2026 (principles decided by Linh: same as the insurance benchmark; wording by Claude, approved by Linh) · commit: 4807e5b

These rules go into the LLM judge's fixed prompt (task 2.5) and apply identically in every experiment.

**A. Conflicting or unclear facts in the brief**
- Refund amount needing a store manager ($100 vs $200): **either value is correct**, and so is flagging it. The gold standard sets refund approval as a threshold rule; an engine answer with a store-manager refund approval threshold at either value counts as a match.

**B. Matching engine requirements to gold requirements** (same as the insurance benchmark)
- **Merged:** one engine requirement that fully covers two (or more) gold requirements counts as a **match for each** of them.
- **Broader or vaguer:** an engine requirement too general to test against a gold requirement is **no match**.
- **Extra but sensible:** in scope and reasonable but not in the gold standard is **neutral**. Each is listed in the run's score report for Linh to review; good ones are added at the re-review, with the date recorded below.

**C. Invalid**
- Anything outside the scope areas: manage inventory; manage sales transactions; process returns and refunds; manage suppliers and purchasing; replenish stock across stores; manage staff rostering (e.g. payroll, marketing, financial reporting beyond operational sales are out).
- Anything from off-topic items in the brief (e.g. the Instagram giveaway).
- Invented facts: figures, systems or rules not stated in or reasonably implied by the brief.
- Duplicates: two engine requirements that say the same thing; the second counts as invalid.
- **Keep, don't discard:** out-of-scope items are listed separately in the score report under "Future scope" for Linh to review. They still count as invalid for scoring.

**D. Must-have vs nice-to-have**
- **Must-have:** every requirement and rule needed to deliver the six scope areas and every control that prevents lost stock, wrong sales or money paid wrongly: online orders limited to available stock, reorder points, transfers recorded at dispatch and receipt, discount approval over 10%, refund policy and proof of purchase, refund approval threshold, PO approval over $2,000, goods-receipt checks, supplier invoice matching, stock adjustment authorisation over $250, traceability of adjustments, refunds and approvals, rosters respecting availability, award obligations and minimum staffing.
- **Nice-to-have** (`must_have: false`): dashboards and report formats, notifications and reminders, and convenience features.
- Coverage (H1) is measured on must-haves only; nice-to-haves are reported separately.

**E. Transfer case protection**
- Once the gold standard is committed, this case is not opened during engine tuning (Phases 4–6), and the engine is not adjusted based on its results. It is unlocked only for scoring. Results are recorded separately from the insurance benchmark.

## 2. Build log

| Date | What was done | Hrs | Commit |
|---|---|---|---|
| 20 Dec 2026 | Scenario defined by Linh (setting, scope, problems, people and systems, rules, mixed-source brief; thinking done the week of 14 Dec, not written down at the time). problem.md drafted by Claude from Linh's scenario; thresholds and dates in the brief are placeholders for Linh to confirm or change. | | |
| 29 Dec 2026 | Capability outline approved by Linh (6 capabilities, set 20 Dec; confirmed 29 Dec). Full gold standard (HomeNest: L4 activities, steps, rules, requirements) drafted by Claude from the brief only, for Linh's review. | | |

## 3. Re-review (at least a week after building)

Re-reviewed on: ____ · changes made:
-
