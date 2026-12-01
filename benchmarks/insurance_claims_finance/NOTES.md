# Insurance claims finance (Titan Car Insurance): notes

**Built by:** Linh Nghi (BA) · **Role:** benchmark domain
**Source:** synthetic. A fictional Australian car insurer, modelled on the *type* of problem only. No client material: deliberately a different line of insurance (general insurance, car) from any client work.

**Scenario (Linh, 2 Dec 2026):** Titan Car Insurance, car insurance only, Australia only, 10 years old, ~1,000 claims a month, finance team of 10 from C-suite to operational staff. In scope: paying claimants and repairers; claim reserves; collecting excesses and premiums; recoveries from at-fault parties and salvage. Pain points: spreadsheets, duplicate payments, slow approvals, manual reconciliation, recoveries not chased, claims leakage, fraud. Brief format: CFO email + stakeholder workshop notes + forwarded complaints.

**Deliberate test features in problem.md** (the engine should handle these, not copy them blindly):
- Conflicting approval limit for team leaders ($20,000 vs "$25,000 now?"), unresolved in the brief.
- Repeated points in different words (e.g. reserves not updated; excess missed).
- An off-topic item (Christmas party budget) that must not become a requirement.

## 1. Acceptance rules (write and commit BEFORE the gold standard)

Written on: ____ · commit: ____

- What a correct answer must contain:
  -
- How borderline cases are judged (e.g. two requirements merged into one; a requirement worded more broadly than the gold one):
  -
- What counts as invalid (out of scope, invented, duplicate):
  -

## 2. Build log

| Date | What was done | Hrs | Commit |
|---|---|---|---|
| 2 Dec 2026 | Scenario defined by Linh (setting, scope, pain points, actors/systems, rule areas, brief format). problem.md drafted by Claude from Linh's inputs; figures (approval limits, $800 excess, $180k duplicates, $42k bank-detail fraud, 6-day month-end, $300k unrecovered, 30-day demand) are placeholders for Linh to confirm or change. | | |

## 3. Re-review (at least a week after building)

Re-reviewed on: ____ · changes made:
-
