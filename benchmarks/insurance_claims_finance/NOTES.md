# Insurance claims finance (Titan Car Insurance): notes

**Built by:** Linh Nghi (BA) · **Role:** benchmark domain
**Source:** synthetic. A fictional Australian car insurer, modelled on the *type* of problem only. No client material: deliberately a different line of insurance (general insurance, car) from any client work.

**Scenario (Linh, 2 Dec 2026):** Titan Car Insurance, car insurance only, Australia only, 10 years old, ~1,000 claims a month, finance team of 10 from C-suite to operational staff. In scope: paying claimants and repairers; claim reserves; collecting excesses and premiums; recoveries from at-fault parties and salvage. Pain points: spreadsheets, duplicate payments, slow approvals, manual reconciliation, recoveries not chased, claims leakage, fraud. Brief format: CFO email + stakeholder workshop notes + forwarded complaints.

**Deliberate test features in problem.md** (the engine should handle these, not copy them blindly):
- Conflicting approval limit for team leaders ($20,000 vs "$25,000 now?"), unresolved in the brief.
- Repeated points in different words (e.g. reserves not updated; excess missed).
- An off-topic item (Christmas party budget) that must not become a requirement.

## 1. Acceptance rules (write and commit BEFORE the gold standard)

Written on: 2 Dec 2026 (decisions by Linh; wording by Claude, approved by Linh) · commit: b45bd6b (brief: a51da65)

These rules go into the LLM judge's fixed prompt (task 2.5) and apply identically in every experiment.

**A. Conflicting or unclear facts in the brief**
- Team leader approval limit ($20,000 vs $25,000): **either value is correct**, and so is flagging it. The gold standard sets the limits as a delegation of authority table (one rule with all levels); an engine answer that captures a delegation of authority table with any reasonable values for the conflicting level counts as a match.

**B. Matching engine requirements to gold requirements**
- **Merged:** one engine requirement that fully covers two (or more) gold requirements counts as a **match for each** of them.
- **Broader or vaguer:** an engine requirement too general to test against a gold requirement (e.g. "The system shall manage excesses" vs specific excess requirements) is **no match**.
- **Extra but sensible:** an engine requirement that is in scope and reasonable but not in the gold standard (e.g. audit logging) is **neutral**: not counted as correct or invalid. Each one is listed in the run's score report for Linh to review; genuinely good ones are added to the gold standard at the re-review, with the date recorded below.

**C. Invalid**
- Anything outside the four scope areas: paying claimants and repairers; claim reserves; collecting excesses and premiums; recoveries from at-fault parties and salvage. (E.g. premium setting, underwriting, policy sales.)
- Anything from off-topic items in the brief (e.g. the Christmas party budget).
- Invented facts: figures, systems or rules not stated in or reasonably implied by the brief.
- Duplicates: two engine requirements that say the same thing; the second counts as invalid.
- **Keep, don't discard:** invalid out-of-scope items are listed separately in the score report under "Future scope" for Linh to review as possible future work. They still count as invalid for scoring.

**D. Must-have vs nice-to-have**
- **Must-have:** every requirement and rule that stops money being lost or paid wrongly, and every requirement needed to deliver the four scope areas. This includes duplicate payment prevention, bank detail change verification, delegation of authority approvals, segregation of duties, payment holds, excess and overdue premium deductions, GST treatment, reserve updates, recovery and salvage tracking, and reconciliation.
- **Nice-to-have** (`must_have: false`): speed or timing targets, report formats and convenience features.
- Coverage (H1) is measured on must-haves only; nice-to-haves are reported separately.

## 2. Build log

| Date | What was done | Hrs | Commit |
|---|---|---|---|
| 2 Dec 2026 | Scenario defined by Linh (setting, scope, pain points, actors/systems, rule areas, brief format). problem.md drafted by Claude from Linh's inputs; figures (approval limits, $800 excess, $180k duplicates, $42k bank-detail fraud, 6-day month-end, $300k unrecovered, 30-day demand) are placeholders for Linh to confirm or change. | | |
| 2 Dec 2026 | Outline agreed by Linh (7 capabilities, 7 L2, 17 L3). Claim payments drafted by Claude in full; Linh reviewed: customer payments go in a batch; claims leakage to be covered. **Brief changed** (after a51da65, before any gold commit) to add: customer payments in a batch; a claims-leakage workshop bullet (no quote on file, invoice over approved quote, payments over policy allowance, claims that should have been declined), from Linh's pain points. Payee management and Payment controls drafted by Claude for Linh's review. | | |
| 2 Dec 2026 | Linh confirmed: verify bank details for new payees too; confirm changes using contact details already on file. (These edits were overwritten by an editor auto-save before commit 7c682b5; restored 9 Dec.) | | |
| 9 Dec 2026 | Drafts for capabilities 1–3 restored. Claim reserving, Excess and premium collection, Recoveries and Finance reconciliation drafted by Claude from the brief only, for Linh's review. | | |

## 3. Re-review (at least a week after building)

Re-reviewed on: **20 Dec 2026** (11 days after the 9 Dec build). Review decisions provided by Linh on 20 Dec 2026 (from a review done the week of 14 Dec; nothing was written down at the time). Applied to the gold files by Claude the same day. Acceptance rules (section 1) unchanged.

**Overall:** keep the seven capabilities; targeted corrections to make requirements testable, strengthen controls, and move reporting/convenience aspects to nice-to-have.

Changes made:
- Claim payments: REQ-F-003 (no double excess deduction), REQ-F-011 (GST treatment from registration + business use), REQ-F-012 (batch excludes unverified payees), REQ-F-005 (batch frequency left to RUL-004, not the requirement).
- Payee management: REQ-F-014 (confirm using contact details on file), REQ-F-015 (record verification outcomes for new payees and changes), REQ-F-016 (independent verification for new payees).
- Payment controls: REQ-F-018 (only authorised staff change the delegation table; changes recorded), REQ-F-021 (duplicates on invoice number or amount too), REQ-F-024 (authorised release with evidence), REQ-F-027 (explicit comparison with the policy allowance). Team leader $20,000/$25,000 treatment unchanged.
- Claim reserving: REQ-F-031 (reserve must be reviewed and updated or confirmed on an approved quote); REQ-F-033 split: accurate month-end figures (must-have) + board report format (new REQ-F-049, nice-to-have).
- Excess and premium: new REQ-F-048 (track excess collection status and outstanding amounts, must-have).
- Recoveries: REQ-F-038 (record demand date; show recoveries with no demand in 30 days, must-have) + alert as new REQ-F-050 (nice-to-have); REQ-F-040 (outstanding amounts and overdue follow-ups); REQ-F-042 (identify overdue salvage proceeds, must-have) + alert as new REQ-F-051 (nice-to-have).
- Finance reconciliation: REQ-F-045 (identify unmatched and duplicate transactions), REQ-F-046 (record adjustments and resolutions), REQ-F-047 (auditable sign-off).
- Unchanged: REQ-F-029 stays nice-to-have; all other priorities unchanged.
