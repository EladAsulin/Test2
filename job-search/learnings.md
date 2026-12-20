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

## Retrospective 2026-12-20 (week 2)
Sources: `tracker.csv` (J0056–J0100), daily lists 2026-12-14 to 2026-12-20, `funnel.py`.

**Data (n)**
- Applications reported by Elad: **0** (week 1: 0). `funnel.py`: "no applications". Nothing has reached the ≥21-day decision window, so no outcome can be judged.
- Packages prepared and not submitted: 4. J0001 WIDER, J0003 Riverside and J0004 Solara have been ready since 12-09 (11 days). J0051 Pentera has been ready since 12-13 and was verified on 12-15.
- Jobs found this week (12-14 to 12-20): 45. A: 1, B: 12, C: 29, ungraded: 3 (J0056 invalid, J0074 and J0100 "לא מאומת"). Week 1 (12-09 to 12-13): 55, with A: 13, B: 31, C: 11. The A share fell from 24% to 2%.
- By day: 12-14: 0 A / 2 B · 12-15: 1 A (J0059) / 1 B · 12-16: 0 / 1 · 12-17: 0 / 0 · 12-18: 0 / 3 (12 C) · 12-19: 0 / 3 (10 C) · 12-20: 0 / 2 (5 C). **The last A was J0059 on 12-15.** Since 12-17 there have been 0 new A items, and the volume that came back on 12-18/19 was mostly C.
- Sources this week: AllJobs 7, Lever 5, Workable 4, Remotive 3, Drushim 3, 18 others with 1–2 each. LinkedIn posts: 0 usable. Every hit was a personal profile, so all were excluded under the 12-14 rule.

**Observations**
1. **J0059 Superside closed about 2 days after we found it** through a Remotive mirror ("posted yesterday", found 12-15, gone when Elad checked on 12-17). The mirrors still show it as live (Lever, The Hub, Builtin LA on 12-19/20). This confirms the 12-17 note: mirrors lag behind and outlive the real ad. n=1, but it agrees with playbook rule 2 (speed).
2. **Freshness can't be verified.** The network blocks page fetches for jobify360 (today it didn't even resolve), Lever, Workable, Builtin, IxDF, Framer and others. The freshness factor (15 points) therefore usually lands at ¼–½. A job that fits well on content but has an unknown date tops out around 70–75, so the A drought is partly a measurement effect and not only a market effect. Example: J0094 fits at A level on content and scored 74.
3. **Index saturation.** Most results each day are jobs already tracked (WIDER, Vinst, Artlist ×7, Navan, Tenengroup, Superside…). Broader queries (12-18 onward) brought volume but almost no quality: 22 C against 6 B over 2 days. In this niche, Israel seems to produce only about 1–3 relevant new roles a week.
4. **Mirror dating trick.** jobsglitch/Jobgether IDs are MongoDB ObjectIds. The first 8 hex digits are a Unix timestamp, which showed that J0094 first appeared on 2026-06-13. This can unmask reposts even when page fetches are blocked.
5. **Tooling bug fixed.** `funnel.py` counted `closed` (J0059) and `invalid` (J0056) rows as applications ("applied 2"). Both statuses are now excluded, so the funnel correctly shows 0 applications.

**Diagnosis:** the leaky stage is still **prepared → submitted**, the same as week 1. Targeting can't be evaluated without submissions. By rule 2 (apply within 24–72h, ceiling ~96h), the three 12-09 packages are probably past their useful window. Each needs a quick "still open?" check by Elad, then submit or close.

**Decision on the playbook: no change. SKILL.md stays at v1, with no version bump.**
- Reasoning: §F step 5 changes rules only "when the data supports it", and research-based rules stay unless personal data clearly contradicts them with reasonable n. We have 0 applications and 0 outcomes, so no rule can be re-ranked. The Superside case (n=1) supports rule 2 and doesn't contradict it. The 12-17 note (verify A-grade remote roles on the company careers page, treat as same-day) is already logged here. It is a scan-side practice, not an application rule.
- **No experiment started.** E1, E2 and E4 need submitted applications, so they stay `planned`. E3 has 0 data points and stays `collecting`.
- **Process proposals (no outcome data needed, so not playbook rules):**
  - (a) Give every prepared package a **48h submit-or-drop decision**, and log `closed`/`skipped` with the reason if it's dropped.
  - (b) Keep the daily list lean. When a top item can't be verified, ask Elad to open the LinkedIn original (date and applicant count) rather than scanning wider.
  - (c) Ask Elad to allow jobify360.co.il, jobs.lever.co, jobs.workable.com and builtin.com in the session's network settings, so freshness can be scored properly.
- **Revisit when:** 5+ applications are logged (start E1/E2), or 10+ outcomes change.
- Confidence: high that nothing can be concluded about outcomes. Medium that the A drought is part measurement (freshness cap) and part market saturation.
