# Learnings: what works and what doesn't

Updated by the retrospective step in `.claude/skills/job-application/SKILL.md`.
Each entry: date · what we saw (with n) · conclusion · confidence · what changed in the playbook.

## Active experiments
Rules: alternate arms within the same role type (odd/even job id), judge only items ≥21 days old
(applications) / ≥14 days (messages), decide by the rules in the application skill §F.
CV-wording A/B tests are off the table: they need ~430 applications per arm.

| # | Hypothesis | Arm A | Arm B | Metric | Stop rule | Status |
|---|---|---|---|---|---|---|
| E1 | Company site beats Easy Apply | `E1-site` | `E1-easy` | any human response ≤21d | 20 per arm or 6 weeks | planned (B-grade jobs only; A-grade always use site) |
| E2 | "Applied, here's why" note (T10) to the hiring manager raises response | `E2-note` | `E2-none` | response ≤21d | 20 per arm | planned |
| E3 | Applying ≤24h after posting beats 2–7 days | (observational: `hours_after_post`) | | response ≤21d | review at 30 applications | collecting |
| E4 | Outreach message A vs B (to be written once the profile exists) | `E4-A` | `E4-B` | positive reply ≤14d | ~40 per arm | planned |

## Log
_(empty: first retrospective after ~10 applications)_

## Retrospective 2026-12-13 (week 1)
- Data: 55 jobs tracked (A: 15, B: ~29, C: ~11), 3 packages prepared (J0001, J0003, J0004), **0 applications reported**. n=0, so there is nothing to decide yet.
- Observation (scan, not outcomes): most good jobs surface through mirrors (Jobify360, Builtin, Dreamwork/Freehire, Remotive). Many are reposts or old, and freshness can't be verified here.
- Leaky stage: **prepared → submitted**. The bottleneck is the user's time and decisions, not targeting.
- Playbook: no change (stays v1). No experiment started, because no applications yet.
- Next: once 5+ applications are logged, start E1/E2 per the plan.

- 2026-12-17: J0059 Superside (found via Remotive mirror, "posted yesterday") was already gone when Elad checked 2 days later. Mirror listings can lag or outlive the real ad: for A-grade remote roles, flag "verify on company careers page" and treat them as time-critical (same-day).
