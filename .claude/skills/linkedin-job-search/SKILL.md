---
name: linkedin-job-search
description: Daily scan for new job postings (LinkedIn first, then other boards) matching job-search/profile.md. Produces job-search/jobs/YYYY-MM-DD.md and appends to job-search/tracker.csv. Use when asked to find jobs or for the scheduled daily run.
---

# Daily job scan

## 0. Load context
- Read `job-search/profile.md`. If it still contains `TODO`, stop and tell the user what is missing.
- Read `job-search/tracker.csv` (for dedupe) and `job-search/learnings.md` (which kinds of jobs got responses → rank them higher).

## 1. Search (LinkedIn first)
The cloud environment cannot browse linkedin.com directly, and logging in with a bot is against
LinkedIn's rules. Use **WebSearch** against the public, indexed job pages:

> **Lesson from the first run (2026-12-09):** the search tool ignores `site:linkedin.com/jobs/view`.
> LinkedIn jobs surface through mirrors instead: **jobify360.co.il** (URL `jobs/<LinkedIn job id>-in`, so the
> original is `https://www.linkedin.com/jobs/view/<id>`), **builtin.com**, AllJobs, Drushim, Marketing Monk
> (Comeet-sourced), The Muse, Workable. Page fetching is blocked in the cloud environment, so freshness often
> can't be verified: say so in the list and mark listings with a visible date older than 30 days.
> When the original URL isn't known, give a LinkedIn search link:
> `https://www.linkedin.com/jobs/search/?keywords=<title>%20<company>&location=Israel`.

> **Permanent rule from Elad (2026-12-14): never link to a person's profile.** A LinkedIn item goes into the list
> only with a link to the job ad itself or to the recruiting post itself. Never use a `linkedin.com/in/...` profile URL.
> Why: on 12-14, J0056 linked to a freelancer's profile ("one man production house"). That profile had no
> recruiting post, and the freelancer was looking for clients, so the item was not a job.
> - Before an item that came from a profile or a search snippet enters the list, confirm the actual post or ad
>   recruits for a role.
> - No direct link to the post or ad → leave the item out.
> - Can't verify the item → write "לא מאומת" next to it instead of a score/grade.
> - A snippet saying "We're hiring" next to a person's name is not proof. Freelancers advertise themselves the same way.
> - In the email, put plain URLs in the href. Gmail may still show them wrapped in google.com/url when you view them.

- For each target title T and location L in the profile, run queries like:
  - `site:linkedin.com/jobs/view "T" L`
  - `site:linkedin.com/jobs/view "T" L "Easy Apply"` (optional)
  - Hebrew variants for Israeli jobs, e.g. `site:linkedin.com/jobs/view "מנהל/ת מוצר" ישראל`
- Then the secondary sources listed in the profile (e.g. Comeet `site:comeet.com/jobs`,
  Greenhouse `site:boards.greenhouse.io`, Lever `site:jobs.lever.co`, Ashby `site:jobs.ashbyhq.com`,
  AllJobs, Drushim, company career pages of the profile's target companies).
- Also search LinkedIn **posts** where people announce hiring (`site:linkedin.com/posts "hiring" "video editor"`,
  `site:linkedin.com/posts "מחפשים" "עורך וידאו"`): many creative/video jobs are only announced as posts.
  The "apply" route for these is a direct message to the poster.
- Prefer results from the last 1–3 days. Applying early matters (see the application skill).
- Send independent searches in parallel. Aim for 15–40 candidate postings before filtering.

For promising results, open the posting (WebFetch, or the web-fetch agent) to read the real
requirements, location/remote policy, posting date and applicant count when shown.

## 2. Filter
Drop: already in tracker.csv (same URL, or same company + same title within 30 days), hard
mismatches with the profile's deal-breakers, likely scams, and jobs older than 30 days unless
the company is on the target list.

## 3. Score each job 0–100
| Factor | Weight |
|---|---|
| Must-have skills / experience overlap with CV | 35 |
| Title & seniority fit | 20 |
| Location fit per profile.md "Location" (remote or bike radius = full; partial list = ½; else 0 → usually drop) | 15 |
| Freshness (≤24h = full, ≤3d = ¾, ≤7d = ½, older = ¼) | 15 |
| Company preference (target list, industry, size) | 10 |
| Boost from learnings.md (similar jobs got responses) | ±5 |

Grade: **A** ≥ 75 (apply today), **B** 60–74 (apply this week), **C** < 60 (list briefly, skip unless the user wants it).

## 4. Write the daily list `job-search/jobs/YYYY-MM-DD.md`
```
# משרות חדשות - YYYY-MM-DD
סיכום: N משרות חדשות (A: x, B: y, C: z). מקורות: …

## A - להגיש היום
### 1. <Title> - <Company> (<score>)
- 📍 Location / remote · 🕒 posted <when> · 👥 applicants <if known>
- 🔗 <url> · Apply route: Easy Apply / company site (ATS: Workday/Greenhouse/Comeet…)
- למה מתאים: 2–3 bullets mapping requirements → user's experience
- פערים: what's missing and how to address it
- ⚠️ flags (ghost/repost/scam/visa) if any
- צעד מומלץ: e.g. "apply on company site + message the hiring manager <name/title if public>"

## B - השבוע
(same, shorter)

## C - לידיעה
one line each
```

## 5. Append to `job-search/tracker.csv`
One row per new A/B job (C jobs too, with status `skipped`) using the existing header.
Leave application columns empty; `status=new`. Use the next free `id` (J0001, J0002…).

## 6. Deliver
- Email the A+B list to the user (Gmail `send_message` to the user's own address, subject
  `משרות חדשות YYYY-MM-DD: N (A: x)`, HTML body: one block per job with title, company, link, why, next step).
  If there are 0 new A/B jobs, send a one-line email anyway so the user knows the scan ran.

## 7. Finish
- Run `python3 job-search/scripts/funnel.py --brief` and add its output at the bottom of the daily list.
- If it's Sunday (or 10+ outcomes changed since the last retrospective), run the retrospective in
  `.claude/skills/job-application/SKILL.md`.
- Commit `job-search/` with message `jobs: daily scan YYYY-MM-DD (N new)` and push.
  If the push fails, back up `.claude/` + `job-search/` to Google Drive (see job-search/README.md "Backup").
- Reply with the A-list only (title, company, link, one-line why).
