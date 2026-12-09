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
