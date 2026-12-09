---
name: job-application
description: Playbook for applying to a specific job (tailored CV notes, cover letter, screening answers, referral and outreach messages, follow-ups) plus the weekly retrospective that updates this playbook from real results. Use when the user says "prepare an application for J00xx", "I applied to…", reports an outcome, or asks for a retrospective.
---

# Job application playbook (evolving)

Built on five research reports in `job-search/research/` (studies & data, forums, recruiter side,
Israel market, outreach & AI). **This file changes over time:** the "Current playbook" section is
rewritten by the retrospective (section F), and every change is logged at the bottom.

> Hard limits: the agent **prepares**, the user **submits**. No logging in to LinkedIn, no auto-apply,
> no automated messages: LinkedIn User Agreement §8.2 forbids bots and extensions and accounts get
> restricted. Never invent or inflate facts, never use hidden "white text" keywords or prompt
> injection (ATSs flag it as fraud).

---

## Current playbook: v1 (2026-12-09, from research only, no personal data yet)

Ranked by strength of evidence. Retrospectives may re-rank, add or delete rules.

1. **Referral first, then apply.** Referred candidates are hired roughly 4–10x more often (Lever: 1 in 16
   vs 1 in 152; Ashby: ~1% of applications, ~17% of hires). Only *real* referrals work, i.e. someone who
   can vouch or at least has spoken with you; cold "refer me" asks to strangers barely beat applying.
   In Israel, get submitted via the company's "חבר מביא חבר" *before* applying yourself; a later
   referral often doesn't count.
2. **Speed: apply within 24–72h of posting** (hard ceiling ~96h). Recruiters start screening in the first
   days, and applications are front-loaded. Jobs older than 30 days or reposted repeatedly are likely ghosts: skip
   unless it's a target company.
3. **Company site/ATS over Easy Apply for jobs you care about** (~9–11% vs ~3% interview rate in vendor
   data; contested). Easy Apply = only for B-grade jobs; there the LinkedIn profile *is* the application.
4. **Pass the knockouts.** Fast rejections come from screening answers (location, work authorization,
   years, salary), not from AI reading the CV. Answer truthfully but precisely: never leave required fields blank.
5. **Tailor to the must-haves.** ATS AI (Workday HiredScore, Ashby, LinkedIn Hiring Assistant) grades the CV
   *per requirement*. Make each must-have visible as an explicit line with evidence, mirror the posting's
   title and exact keywords (only for skills actually held). Tailored CVs ~1.5–1.8x more interviews.
6. **"Applied, here's why" note to the hiring manager within 24–48h** (template T10). Short, one
   quantified match to a line in the posting. Strongest cheap add-on reported in forums.
7. **Cover letter only when there's a field for it, or the role is competitive:** 150–250 words, tailored,
   no AI voice. Generic letters ≈ no letter.
8. **Follow up twice, then stop:** day 3–5 and day 10–12 (business days); contact a 2nd person at the
   company around day 7. No response after 21 days = ghosted.
9. **Quality over volume.** ~5–10 high-quality applications + outreach threads a day beat 50 blasts.
   Auto-apply bots measured at 0.1–0.6% interview rate.
10. **Write like a human:** see the anti-AI-voice list in section D.

---

## A. Triage (5 min)
Read the posting (WebFetch / web-fetch agent) and the user's `profile.md` + CV.
- Extract: must-haves (≤6), nice-to-haves, knockout signals (location, years, language, clearance),
  ATS (from the apply URL: Comeet, Greenhouse, Lever, Ashby, Workday…), posting age, applicant count.
- Fit check: for each must-have, list real evidence from the CV or mark **gap**. 2+ unbridgeable gaps → tell
  the user honestly and recommend skipping.
- Red flags: payment requested, WhatsApp/Telegram-only contact, Gmail "recruiter", vague company,
  salary far above market → warn, do not prepare.
- Content check: search what the company actually does. Adult/NSFW content, gambling, forex → tell the
  user and ask before preparing (EverAI, 2026-12-09: "AI companionship" with explicit content).
- Still open? Search the title + company on 2–3 boards; a board saying "no longer accepting" or a
  6+ month-old post → mark `skipped` with the reason (Navan, 2026-12-09).

## B. Find the warm path (10 min, the highest-leverage step)
Via WebSearch (public info only):
- Hiring manager: `site:linkedin.com/in "<team> manager" "<Company>"`, check the posting's "reports to",
  and look for "we're hiring" posts.
- Recruiter who covers this function at the company.
- Warm connections: ask the user, "do you know anyone at <Company>? alumni from <school/unit/previous
  employer>?" Suggest the 2–3 most promising people to contact.
Record contacts in the application folder. **Never scrape or guess-and-blast emails.**

## C. Build the package → `job-search/applications/<id>-<company>-<slug>/`
1. `fit.md`: the must-have → evidence table, gaps and how to address them, the posting's keywords.
2. `cv-notes.md`: concrete edits to the base CV for this job:
   - headline/title line mirroring the posting's title
   - re-order bullets so the must-have evidence is in the top third
   - add missing keywords that are *true*; quantify (number, scale, result)
   - format rules: one column, text-based PDF or DOCX, no tables/text boxes/header-footer contact info
     (Workday parses worst), standard section headings
   - Israel: 1 page (2 if senior), English for high-tech/global companies, Hebrew for local/non-tech
     (follow the posting's language); military service as one short line; no photo/ID number; show
     reserve-duty (מילואים) gaps neutrally with dates
   - over 45: show the last 10–15 years
   If the user has a text CV, write the full tailored version as `cv-tailored.md`.
3. `cover-letter.md` (only if rule 7 applies): hook naming something specific about *this* team/product →
   2 evidence paragraphs mapped to their top must-haves → short close. 150–250 words.
4. `answers.md`: screening questions. Salary: a gross monthly range in ₪ (ברוטו) based on market data, with
   the user's floor; "flexible, depending on the full package" is fine. Years/skills: exact and truthful.
5. `outreach.md`: the chosen messages from the templates in
   `job-search/research/outreach-and-ai-tactics.md` §1.3, fully filled in:
   - T10 "applied, here's why" → hiring manager (default)
   - T3 → recruiter (logistics + 3-point fit)
   - T2 connection note when not connected (**≤200 characters on free LinkedIn**, 300 on Premium)
   - T5 → T6 when there is a warm-ish contact: chat first, referral ask later (with forwardable blurb)
   - T7/T8 follow-ups pre-written with dates
6. `checklist.md`: what the user should do, in order, with links and dates:
   referral first → submit (channel) → send T10/T3 → follow-up dates.

## D. Quality gate (before showing the user)
- Every claim traceable to the CV/profile. No invented numbers.
- Anti-AI-voice pass, remove:
  - words: delve, tapestry, testament, underscore, pivotal, intricate, nuanced, showcase, leverage,
    spearhead, synergy, robust, seamless, foster, landscape, realm, navigate, elevate, harness, unlock,
    embark, meticulous, passionate, results-driven, esteemed
  - openers: "I am writing to express…", "I am thrilled/excited to apply", "I hope this message finds you well"
  - patterns: rule-of-three lists everywhere, "not only… but also", em-dash in every paragraph,
    generic company praise, uniform sentence length
  - fix: replace each adjective with evidence, cut the first sentence, name one specific thing about this team
- Outreach messages: under 100 words (DMs ≤ ~400 characters), one concrete proof point, one small ask.
- Read-aloud test: does it sound like the user talking to a colleague?

## E. Log it
When the user confirms submission, update the row in `job-search/tracker.csv`:
`status=applied, applied_date, channel (referral|company_site|easy_apply|agency|email),
cv_version, cover_letter (yes/no), outreach (none|T10|T3|T2|T6…), referral (none|weak|strong),
hours_after_post, experiment` (the arm, if part of an experiment).
On every later event: update `status` (rejected/screen/interview/offer/ghosted/withdrawn), `last_update`,
and `outcome_stage` = the furthest stage reached. Ask for rejection reasons/feedback, and note them in `notes`.

## F. Retrospective: how the playbook evolves
Run weekly (Sunday daily-scan) or when 10+ outcomes changed, or on request.
1. `python3 job-search/scripts/funnel.py`. Only count applications ≥21 days old (messages ≥14 days)
   as decided, and don't judge younger cohorts.
2. Diagnose the leaky stage:
   - few responses → targeting/CV/channel/speed problem
   - responses but no screens passed → knockout answers, salary, or the pitch
   - screens but no offers → interview prep (suggest a prep session)
3. Read active experiments in `learnings.md`. For each arm, compute successes/trials. Decision rules (small n):
   - directional only; switch when one arm is clearly ahead, e.g. ≥5 positives vs 0 after ~40 tries,
     or Beta-posterior P(better) > ~85%
   - never A/B CV wording on cold applications (needs ~430 per arm); test big levers:
     channel, speed, referral, outreach yes/no, message template (~60 per arm)
   - alternate arms within the same role type (odd/even), never "A this week, B next week"
4. Write a dated entry in `learnings.md` (what we saw with n, conclusion, confidence).
5. **Update the "Current playbook" above**: re-rank/add/remove rules only when the data supports it, bump the
   version (v1 → v2…), and add a line to the changelog below. Keep research-based rules unless personal
   data clearly contradicts them with reasonable n.
6. Start the next experiment if one finished. Tell the user what changed and why in 3–5 lines.

---

## Changelog
- **v1, 2026-12-09:** initial playbook from deep research (5 reports). No personal data yet.
