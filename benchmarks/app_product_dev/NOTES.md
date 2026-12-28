# App product development (BookFlow Australia): notes

**Built by:** Linh Nghi (BA) · **Role:** transfer domain A
**Source:** synthetic. Fictional company; no client material.

**Scenario (Linh, 20 Dec 2026):** BookFlow Australia, a Brisbane SaaS company (~35 staff) selling a subscription booking app to small businesses (salons, fitness studios). In scope: collect and assess feature requests; prioritise the backlog; plan releases; develop and test features; approve and deploy releases; monitor and manage customer feedback. Out of scope: financial accounting, payroll, company administration. People: CEO, Head of Product, Product Manager, BA, Development Lead, developers, QA tester, Customer Support Manager, Sales Manager. Systems: Jira, GitHub, GitHub Actions, Zendesk, Slack, Figma.

**Deliberate test features in problem.md** (the engine should handle these, not copy them blindly):
- Conflicting expectation: Sales wants to commit to dates for big prospects; Head of Product says only product can (unresolved).
- Repeated points in different words (priorities changing mid-sprint; requests getting lost).
- An off-topic item (team offsite) that must not become a requirement.

## 1. Acceptance rules (write and commit BEFORE the gold standard)

Written on: 20 Dec 2026 (principles decided by Linh: same as the insurance benchmark; wording by Claude, approved by Linh) · commit: 4807e5b

These rules go into the LLM judge's fixed prompt (task 2.5) and apply identically in every experiment.

**A. Conflicting or unclear facts in the brief**
- Who can commit delivery dates (Sales vs Product): **either answer is correct**, and so is flagging the conflict. The gold standard records a rule that delivery commitments to customers are controlled by product; an engine answer that captures *a* controlled date-commitment process counts as a match.

**B. Matching engine requirements to gold requirements** (same as the insurance benchmark)
- **Merged:** one engine requirement that fully covers two (or more) gold requirements counts as a **match for each** of them.
- **Broader or vaguer:** an engine requirement too general to test against a gold requirement is **no match**.
- **Extra but sensible:** in scope and reasonable but not in the gold standard is **neutral**. Each is listed in the run's score report for Linh to review; good ones are added at the re-review, with the date recorded below.

**C. Invalid**
- Anything outside the scope areas: collect and assess feature requests; prioritise the backlog; plan releases; develop and test features; approve and deploy releases; monitor and manage customer feedback (e.g. pricing, billing, payroll, HR or company admin are out).
- Anything from off-topic items in the brief (e.g. the team offsite).
- Invented facts: figures, systems or rules not stated in or reasonably implied by the brief.
- Duplicates: two engine requirements that say the same thing; the second counts as invalid.
- **Keep, don't discard:** out-of-scope items are listed separately in the score report under "Future scope" for Linh to review. They still count as invalid for scoring.

**D. Must-have vs nice-to-have**
- **Must-have:** every requirement and rule needed to deliver the six scope areas and every control on what is built and released: request capture and assessment, recorded priority, approval and acceptance criteria before development, required tests passing, no open critical defects, security review for personal information, WCAG 2.1 AA, dual release approval, the emergency change process, traceability from release to backlog item, and feedback linked back to product.
- **Nice-to-have** (`must_have: false`): dashboards and report formats, notifications and reminders, and convenience features.
- Coverage (H1) is measured on must-haves only; nice-to-haves are reported separately.

**E. Transfer case protection**
- Once the gold standard is committed, this case is not opened during engine tuning (Phases 4–6), and the engine is not adjusted based on its results. It is unlocked only for scoring. Results are recorded separately from the insurance benchmark.

## 2. Build log

| Date | What was done | Hrs | Commit |
|---|---|---|---|
| 20 Dec 2026 | Scenario defined by Linh (setting, scope, problems, people and systems, rules, mixed-source brief; thinking done the week of 14 Dec, not written down at the time). problem.md drafted by Claude from Linh's scenario; thresholds and dates in the brief are placeholders for Linh to confirm or change. | | |
| 29 Dec 2026 | Capability outline approved by Linh (6 capabilities, set 20 Dec; confirmed 29 Dec). Full gold standard (BookFlow: L4 activities, steps, rules, requirements) drafted by Claude from the brief only, for Linh's review. | | |

## 3. Re-review (at least a week after building)

Re-reviewed on: ____ · changes made:
-
