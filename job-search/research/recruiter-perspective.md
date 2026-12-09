# The Recruiter and Hiring-Manager Side of Applications (2025-2026)

*Research compiled 2026-12-09. Scope: how applications are processed, ranked, rejected and answered from the employer side.*

## Confidence scale and method notes

- **[High]**: vendor's own documentation or help center, or a primary study with stated methodology, often confirmed by more than one source.
- **[Medium]**: a credible secondary source (trade press, a named recruiter or newsletter, a vendor report quoted by others), or a consistent pattern across many practitioner sources.
- **[Low]**: one blog, an unverified statistic, or a vendor marketing claim.

**Method limitations, stated plainly:**
- Direct page fetching was blocked by the session's network allowlist (linkedin.com business pages, support.greenhouse.io, hrdive.com and others).
- Reddit was not reachable by the search tool, so the recruiter AMA threads on r/recruiting, r/humanresources, r/AskHR and r/recruitinghell could not be read directly.
- The shared web-search budget ran out after about 46 queries.
- Everything below therefore comes from search-engine extracts of the pages listed in Sources. Statistics marked [Low] should not be quoted as fact.

---

## 1. How your application is actually processed, by channel

### 1A. LinkedIn Easy Apply

1. **Submission and routing.** An Easy Apply application lands in one of two places [High]:
   - LinkedIn's own applicant view: the free job-posting dashboard, or a LinkedIn Recruiter project.
   - The employer's ATS, if the employer has connected it through **Apply Connect** (Greenhouse, Workday, Zoho and others). In that case the ATS creates a candidate record tagged "LinkedIn" as the source, and a LinkedIn widget inside the ATS shows a real-time summary of your profile.

   You cannot tell from the outside which path a job uses. If a job is only posted on LinkedIn, your application stays on LinkedIn. [Medium]
2. **Knockout screening runs first.** Employers can mark screening questions as "Must-have qualification" and choose to auto-archive anyone who fails, with an automatic rejection email [High, LinkedIn Help].
   - LinkedIn's hirer FAQ says auto-rejection is **on by default** once screening questions are added [High].
   - The rejection message is reportedly sent about 3 days after you apply [Medium].
   - Applicants outside the job's selected country are reportedly tagged "Not a fit" by default [Low-Medium, blog citing LinkedIn Help].
3. **Sorting.** When a job has more than three screening questions, LinkedIn sorts applicants by their answers automatically [High, LinkedIn Help].
   - The **Skills Match** filter shows applicants whose skills and location meet a threshold relative to the job, and alerts the job poster [High].
   - On the candidate side, LinkedIn Premium's "Top applicant" label means you are in the **top 50% of current applicants** (at least 10 applicants needed), based on your profile [High, LinkedIn Help]. It is relative and changes as more people apply. It is not a guarantee of review.
4. **What the recruiter sees first.** A compressed applicant card: photo, headline, current role, education, matched skills, screening answers, and a resume link [Medium]. Your **LinkedIn headline and current title often matter more than the resume** at this first glance [Medium].
5. **AI ranking (if the employer pays for it).** LinkedIn Hiring Assistant evaluates profiles, resumes and screening answers against recruiter-defined qualifications [Medium-High]. Section 4 covers how.
6. **Human review.** Recruiters and hiring managers consistently describe LinkedIn inbound as high-volume and low-signal.
   - The Pragmatic Engineer's 2025 survey of 30+ hiring managers and recruiters found "LinkedIn applications are noticeably low quality" and many applicants lacking basic qualifications [Medium-High].
   - One NYC role received 100+ applications in two hours [Medium].
   - A single resume-vendor dataset claims Easy Apply applications synced to Greenhouse get viewed about half as often as direct portal applications (14% vs 32%) [Low].

**Implication:** Easy Apply works, but your LinkedIn profile *is* the application, and you compete in the largest, least-filtered pool.

### 1B. Company ATS (careers page: Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Comeet)

1. **Parsing.** Your resume is parsed into structured fields. Simple single-column layouts parse best [Medium].
2. **Rules on form answers.** Rules run on your answers to application questions at submission.
   - **Greenhouse** auto-reject rules (Plus/Pro plans) fire on answers to custom questions, reportedly only structured ones (yes/no, single or multi-select). If both auto-advance and auto-reject fire, auto-reject wins. The rejection email can be delayed by hours or days, so a "slow" rejection may still be automatic [High for the rule mechanics; Medium for structured-only].
   - **Ashby** has global auto-reject rules on application questions, including rejecting blank answers. These run at submission [High-Medium].
   - **Workday** lets recruiters flag disqualifying answers. Automatic Stage Routing can decline candidates, for example for work authorization, minimum years, relocation, degree or certification. There is no partial credit for being one year short [Medium].
3. **AI scoring and sorting, not usually rejection.**
   - **Greenhouse Talent Matching** gives match scores or categories against recruiter "calibrations." Greenhouse says it "does not automatically advance or reject candidates." Unparseable candidates are flagged "Needs manual review." It is audited monthly for bias by Warden AI [High].
   - **Workday HiredScore** gives each candidate a letter grade from A to D:
     - Basic qualifications decide A/B versus C/D.
     - Preferred qualifications separate A from B and C from D.
     - Since August 2026, an LLM checks each qualification against the parsed resume and shows a "Fit & Gap" explanation.
     - Recruiters typically start with A and B; C and D are still accessible [High-Medium].
   - **Ashby AI-Assisted Application Review** marks each recruiter-written criterion as meets, does not meet, or undecided, with citations, and redacts PII before sending to the model.
     - Ashby's own VP of Talent describes reviewing 1,500 resumes in 6 hours this way. "No decisions are made for me."
     - Candidates can opt out of AI processing [High-Medium].
   - **Lever Talent Fit** (June 2025) ranks candidates with scoring explanations, and an AI Screening Companion followed [Medium].
   - **SmartRecruiters** computes a hidden Match Score on arrival (job titles, skills, years, education), which recruiters can sort by. SAP closed its acquisition of SmartRecruiters in September 2025 [Medium-Low].
   - **Comeet** auto-creates a profile and emails the first person in the workflow, usually the recruiter, for a preliminary check. It offers questionnaires for top-of-funnel filtering and optional AI prioritization [Medium].
4. **Human review**, typically in score or grade order, then newest first. Applications per recruiter roughly quadrupled from 2022 to 2025 [Medium; figures differ between Greenhouse publications]. Applications per open role were about 244 in 2025 [Medium].
5. **Fraud and verification layer (new in 2025-26).**
   - Greenhouse "Real Talent" bundles spam and fraud detection, matching, and CLEAR ID verification [Medium].
   - In Greenhouse research, 91% of recruiters say they have detected candidate deception, and 18% of US hiring managers say they have caught deepfake applicants [Medium].
   - Gartner predicts 1 in 4 candidate *profiles* worldwide will be fake by 2028 [High that Gartner said it; it is a prediction].

### 1C. Referral

1. The employee submits you through an internal referral form, usually with relationship and notes fields. You enter the ATS tagged "Referral," often in a separate queue or with a priority flag [Medium].
2. **Referrals get a human look much more often.**
   - Ashby's analysis of 38M applications: about **40% of referred candidates reach interview**, while referrals were only about 1% of applications [High that Ashby published it; the comparison to inbound varies by source].
   - Inbound offer rates fell about 70%, from 7 to 2 per 1,000 applications, between 2021 and 2024, as inbound volume tripled [High, Ashby].
   - Older Jobvite figures: referrals take about 29 days to hire versus 39 for job boards and 55 for career sites [Medium].
3. **Referral strength matters.**
   - Recruiter-authored sources rank referrals as hiring manager > teammate > other department.
   - A referral saying "worked with them for two years on X" carries weight. A courtesy or bonus-driven "met at a conference" referral carries little [Medium].
   - Columbia Business School research: referrals only outperform when the referrer is a strong performer [High for the paper].
4. Many tech companies **hire most engineers via outreach and referrals** despite inbound volume [Medium-High, Pragmatic Engineer 2025].

### 1D. Direct DM or cold email to a recruiter or hiring manager

1. The message arrives outside the ATS. If it lands, the recipient either replies, forwards your profile into the ATS with a note (a mini-referral), or tells you to apply and flags it.
2. **Evidence on effectiveness.**
   - interviewing.io's survey-based study found cold outreach to **hiring managers** net positive at FAANG-type companies and neutral elsewhere. Outreach to **recruiters** was net negative at FAANG and small startups [Medium; about 500 respondents, roughly two years old].
   - A 2026 Pin study of outbound recruiting emails found recruiter-signed and hiring-manager-signed messages performed similarly, but that study covers employer-to-candidate messages, not candidate-to-employer [Medium].
   - A survey cited by a vendor says recruiters read about 20% of unsolicited DMs and reply to 4-6%, with short, specific, researched messages reportedly above 30% [Low].
3. Recruiters are split on post-application follow-ups.
   - Some welcome a short note that names the requisition and gives the fit.
   - Others say "a message isn't going to make a difference for someone who isn't ideal for the role."
   - All agree repeated messages after a decline hurt you [Medium].

---

## 2. Top 15 things recruiters say increase your chance of being noticed

| # | Factor | Why (recruiter or system view) | Confidence |
|---|---|---|---|
| 1 | **Get a referral, ideally from someone who has worked with you** | About 40% of referred applicants reach interview versus single-digit inbound rates ([Ashby](https://www.ashbyhq.com/talent-trends-report/reports/referrals)); strength of relationship matters ([Inside Track](https://insidetrackjobs.com/resources/recruiter-referral-decisions/)) | High |
| 2 | **Meet every basic qualification explicitly, in the job's own words** | HiredScore A/B versus C/D depends on basic quals ([Workday release notes](https://doc.workday.com/hiredscore/en-us/workday-hiredscore/hiredscore-release-notes/2026/august/wednesday--5th-august.html.html)); Ashby and Greenhouse AI check criterion by criterion | High |
| 3 | **Answer screening and knockout questions accurately and completely** | Must-have questions auto-reject by default on LinkedIn ([LinkedIn Help](https://www.linkedin.com/help/recruiter/answer/a519651)); blank answers can be auto-rejected in Ashby ([Ashby docs](https://docs.ashbyhq.com/global-application-questions-and-global-auto-reject-rules)) | High |
| 4 | **Make the top third of the resume carry the match** (title, current company, dates, headline) | Ladders eye-tracking: 7.4 seconds initial scan, about 80% of time on name, titles, companies, dates and education ([Ladders PDF](https://www.bu.edu/com/files/2018/10/TheLadders-EyeTracking-StudyC2.pdf)) | High (study is 2018) |
| 5 | **Simple single-column layout with clear section headings** | Ladders: cluttered, multi-column layouts and long sentences scored worst; also parses better | High |
| 6 | **Quantified outcomes, not duties** | Repeated across recruiter posts; 42% of hiring managers flag vague job descriptions ([Resume Genius 2026](https://resumegenius.com/blog/job-hunting/hiring-trends-report-2026)) | Medium-High |
| 7 | **Optimize your LinkedIn profile as the application** (exact target title in headline, skills list, consistent dates) | Easy Apply card shows headline, current role and matched skills ([LinkedIn Apply Connect](https://www.linkedin.com/help/linkedin/answer/a514094)); Hiring Assistant scores profiles ([Foundrole](https://www.foundrole.com/blog/how-recruiters-use-linkedin)) | Medium-High |
| 8 | **Apply early, within about 48-72 hours of posting** | Recruiters review the first batch, and volume piles up fast (100+ in 2 hours) ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/state-of-the-tech-market-in-2025-hiring-managers)); the "24-48 hour" rule itself is mostly blog consensus | Medium |
| 9 | **Apply via the company ATS rather than Easy Apply when both exist, then message the poster** | Easy Apply pool is the noisiest ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/state-of-the-tech-market-in-2025-hiring-managers)); recruiter posts advise applying, then messaging the poster ([LinkedIn post](https://www.linkedin.com/posts/daltonsteve_recruitershiring-managers-i-have-another-activity-7317551767104143364-HJu4)) | Medium |
| 10 | **Proof of work** (portfolio, GitHub, case study, live product) linked near the top | Engineers judge resumes better on projects and concrete work descriptions ([interviewing.io](https://interviewing.io/blog/resumes-suck-heres-the-data)) | Medium |
| 11 | **Be discoverable for outbound**: Open to Work (recruiters-only if employed), follow target companies | Sourced candidates are about 5x more likely to be hired than inbound ([Gem 2025](https://www.gem.com/blog/10-takeaways-from-the-2025-recruiting-benchmarks-report)); "Open to work" and "Engaged with your talent brand" are recruiter filters ([herohunt](https://www.herohunt.ai/blog/the-ultimate-linkedin-recruiter-2025-guide/)) | Medium-High |
| 12 | **Salary answer that overlaps the posted band** | Salary fields are used to disqualify over-budget candidates early ([Indeed](https://www.indeed.com/hire/c/info/salary-expectations-question?co=US)) | Medium |
| 13 | **Verify your identity and keep resume, LinkedIn and portfolio consistent** | Fraud worries are surging: 91% of recruiters report deception ([HR Tech Edge on Greenhouse](https://hrtechedge.com/greenhouse-report-exposes-a-hiring-system-in-crisis-ai-hacks-fraud-fears-ghost-jobs-and-collapsing-trust/)); LinkedIn verification is recommended ([craresources](https://craresources.com/blog/how-to-get-found-by-hiring-assistant-2/)) | Medium |
| 14 | **A short, specific note to the hiring manager** (not a recruiter at FAANG or a small startup) | [interviewing.io](https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-part-1) | Medium |
| 15 | **Show a human voice and specifics; use AI to edit, not to write** | 49% of hiring managers call heavily AI-generated materials a red flag ([Resume Genius](https://resumegenius.com/blog/job-hunting/hiring-trends-report-2026)); 52% find AI drafting or proofreading acceptable ([TopResume](https://topresume.com/career-advice/ai-in-hiring-survey)) | Medium-High |

---

## 3. Top 15 instant-reject triggers

| # | Trigger | Mechanism | Confidence |
|---|---|---|---|
| 1 | **Failing a must-have screening question** (years, degree, certification) | Auto-archive plus rejection email (LinkedIn default); Greenhouse and Ashby auto-reject rules; Workday disqualifying answers | High |
| 2 | **Work authorization or sponsorship answer the employer can't accommodate** | Most common knockout; "No" is often fatal even where sponsorship might be possible ([ajusta](https://ajusta.ai/ats/workday)) | Medium-High |
| 3 | **Location outside the job's country or region** | LinkedIn reportedly tags out-of-country applicants "Not a fit" by default; Skills Match includes location | Medium |
| 4 | **Leaving required application questions blank** | Ashby supports "is empty" auto-reject rules | High-Medium |
| 5 | **Salary expectation well above the band, or junk values like 0 or 999999** | Used as an early budget filter; junk values read as evasion ([Indeed](https://www.indeed.com/hire/c/info/salary-expectations-question?co=US)) | Medium |
| 6 | **Hidden white-text keywords or prompt injection ("ignore previous instructions")** | Recruiters told Built In they would likely disqualify; some tools flag it; 22% of hiring managers have caught it ([Built In](https://builtin.com/articles/hidden-ai-prompts-in-resume)) | Medium-High |
| 7 | **Obvious AI output** (left-in prompt text, generic boilerplate, "I am excited to apply for [Role]") | 19.6% of hiring managers would reject outright ([TopResume](https://topresume.com/career-advice/ai-in-hiring-survey)); the AOL-quoted hiring manager warns against leaving an AI prompt in | Medium-High |
| 8 | **Missing the basic qualifications entirely** (wrong function or level) | Largest share of LinkedIn inbound per Pragmatic Engineer; HiredScore C/D | High |
| 9 | **Unparseable resume** (tables, columns, text boxes, image-only PDF) | Greenhouse flags "Needs manual review"; Ladders: cluttered layouts fail | Medium |
| 10 | **Typos and careless formatting** | "Carelessness … indicates your work will likely be of similar quality" ([AOL](https://www.aol.com/finance/hiring-manager-shares-13-fastest-123500661.html)) | Medium |
| 11 | **Job-hopping pattern** | #1 red flag for 65% of hiring managers ([Resume Genius 2026](https://resumegenius.com/blog/job-hunting/hiring-trends-report-2026)) | Medium |
| 12 | **Unexplained long gaps** | 43% flag ([Resume Genius](https://resumegenius.com/blog/job-hunting/hiring-trends-report-2026)); a one-line explanation helps | Medium |
| 13 | **Signs of fraud: inconsistent dates or titles across resume and LinkedIn, empty or new profile, mismatched identity** | Fraud detection and ID verification in Greenhouse Real Talent; "weirdly empty profiles" called out ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/the-reality-of-tech-interviews)) | Medium |
| 14 | **Copying the job description verbatim** into the resume | Flagged in recruiter LinkedIn posts as an instant negative | Low-Medium |
| 15 | **Repeated pushy follow-ups after a decline, or mass-messaging many employees at one company for referrals** | Recruiter posts: "might hurt your chances for future positions" ([LinkedIn](https://www.linkedin.com/pulse/how-approach-recruiters-linkedin-ciaran-joyce)); duplicate referral asks look bad ([HRLens](https://www.hrlens.io/articles/how-to-ask-for-a-referral)) | Medium |

Note: rejections within minutes almost always come from knockout rules, **not** from AI reading your resume [Medium-High]. The vendors' AI tools (Greenhouse, Ashby, HiredScore, Lever) are documented as sorting or grading tools, not auto-rejectors.

---

## 4. How AI screening and ranking works now, and how to rank higher legitimately

### LinkedIn
- **Hiring Assistant** (global in English since September 2025; "Hiring Assistant 2" announced at Talent Connect in fall 2026, rolling out from November 2026) works like this [Medium-High]:
  - It turns the recruiter's qualifications into many searches.
  - It scores profiles, resumes and screening answers against those qualifications as met, partly met, or not met.
  - It ranks results with Recruiter's standard ranking.
  - It learns from the recruiter's accept and reject feedback.
- Hiring Assistant 2 adds recruiter memory, "why they match" indicators, and **candidate-receptiveness signals** (platform engagement, Open to Work details, InMail response history), plus verification in partner ATSs and voice pre-screening [Medium].
- LinkedIn claims recruiters review 81-83% fewer profiles to find a match [Medium; vendor figure].
- Recruiter search also leans on title and skill matches, profile completeness, activity, and network distance, plus filters such as "Open to work" and "Engaged with your talent brand" [Medium-Low; how these are weighted is not published].

### ATS AI (summary)
| System | Output the recruiter sees | Auto-rejects? |
|---|---|---|
| Greenhouse Talent Matching | Match score or category plus matched skills per calibration | No (documented) |
| Workday HiredScore | A/B/C/D grade plus Fit & Gap explanation | No, it sorts; knockout rules are separate |
| Ashby AI Review | Meets / not met / undecided per criterion, with citations | No; auto-reject rules on form answers are separate |
| Lever Talent Fit | Ranked list with scoring explanations | Positioned as decision support |
| SmartRecruiters SmartAssistant/Winston | Hidden match score, sortable | Not documented as auto-reject |

### How to rank higher, legitimately
1. **Mirror the requisition's qualification language.** LLM evaluators check criterion by criterion. Put each must-have as an explicit, evidence-backed line, for example "5 years building React Native apps (2020-2025, Company X)," not just a keyword list [High-Medium].
2. **Make dates, titles and years of experience easy to compute.** Graders infer "years of X" from date ranges [Medium].
3. **Show preferred qualifications too.** They split A from B in HiredScore [High-Medium].
4. **On LinkedIn:**
   - Put the exact target title in your headline.
   - Keep 15-20 relevant skills, matching job-description wording.
   - Fill in current-role detail.
   - Turn on Open to Work (recruiters-only if employed), since it feeds the receptiveness signals.
   - Verify your identity.
   - Follow target companies.
   - Reply to InMails, even with a "no," because response history is a signal [Medium].
5. **Answer screening questions truthfully and consistently.** They feed both rules and AI scores [High].
6. **Don't game it.** Hidden text is detected and flagged as a negative (about 1% of resumes in Greenhouse's 2025 data; a sevenfold rise per USENIX research) [Medium-High].
7. **Opting out of AI review** (where offered, as in Ashby) sends you to manual review. It is neither a known penalty nor a known advantage [Low].

---

## 5. Outreach messages recruiters say they answer

**What the evidence agrees on [Medium]:**
- Short: under about 100 words, ideally under 400 characters for InMail.
- Specific: name the exact role or requisition ID, and give one concrete point of fit.
- Researched: refer to something real about the team.
- A small, easy ask.
- No attachment dumps, no "can you review my CV," no vague "I'd love to learn more."

Generic InMails get far lower response rates than personalized ones. Vendor benchmarks show personalized messages at about 3x the reply rate of templated ones [Low-Medium].

**Template A: after applying, to the recruiter or job poster**
> Hi [Name], I just applied for [Role] (req [ID]). Quick fit summary: [X years] doing [core requirement], most recently [one quantified result at Company]. I'm based in [location] / authorized to work in [country]. Happy to share more if useful. Thanks for posting it.

**Template B: cold message to a hiring manager**
> Hi [Name], saw [specific thing: team launch, their post, a job opening on your team]. I've spent [N years] on [the exact problem], e.g. [one metric-backed result]. Here's a short example: [link]. I applied for [Role]. Would a 15-min chat be useful, or is there a better person to talk to?

**Template C: asking a former colleague or second-degree contact for a referral**
> Hi [Name], I'm applying for [Role] at [Company] ([link], req [ID]). Since we worked together on [project], would you be comfortable referring me? I've attached my resume and a 3-line blurb you can paste. No worries at all if it's not a fit.

Supply the job ID, resume and a blurb, and give them an easy out ([HRLens](https://www.hrlens.io/articles/how-to-ask-for-a-referral)).

**Template D: replying to a recruiter InMail when not interested (keeps you warm)**
> Thanks [Name], not looking for [X] right now, but I'm interested in [Y-type roles] at [level/location]. Happy to stay in touch.

**What to avoid:**
- A bare "Hi."
- Pasting your whole resume into the message.
- Asking strangers for references or CV reviews.
- Messaging five employees at once.
- Following up again after a clear no.

---

## 6. Sources

**Vendor and official documentation**
- LinkedIn Help: Add screening questions: https://www.linkedin.com/help/recruiter/answer/a519651
- LinkedIn Help: Hirer responsiveness FAQ: https://www.linkedin.com/help/linkedin/answer/a1695157?lang=en-US
- LinkedIn Help: Top Applicant: https://www.linkedin.com/help/linkedin/answer/a548337
- LinkedIn Help: Skills Match filter: https://www.linkedin.com/help/recruiter/answer/a593591
- LinkedIn Help: Post a job in Recruiter: https://www.linkedin.com/help/recruiter/answer/a415043/
- LinkedIn Help: Apply Connect: https://www.linkedin.com/help/linkedin/answer/a514094
- LinkedIn AI transparency (Hire): https://business.linkedin.com/hire/ai-transparency/hire
- LinkedIn Hiring Assistant 2 announcement: https://news.linkedin.com/2026/hiring-assistant-2
- Greenhouse Talent Matching: https://support.greenhouse.io/hc/en-us/articles/41396009937307-Talent-Matching
- Greenhouse Talent Matching data FAQ: https://support.greenhouse.io/hc/en-us/articles/41131616864283-Talent-Matching-Data-Processing-FAQ
- Greenhouse Application rules: https://support.greenhouse.io/hc/en-us/articles/203105595-Application-rules-overview
- Greenhouse "turned away real candidates" release: https://www.greenhouse.com/newsroom/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications
- Greenhouse Benchmark Report, March 2026: https://cdn.prod.website-files.com/6668a687e71e2722fccb8357/69c6a67c710b821d52b0d5d3_Greenhouse_Benchmark_Report_March2026_NorthAmerica.pdf
- Greenhouse 2025 Workforce & Hiring Report: https://cdn.prod.website-files.com/66bf84e70c6fc57dbbe0187e/687530e016ce4153b861335b_Greenhouse_2025WorkforceAndHiringReport.pdf
- Workday HiredScore release notes, August 2026: https://doc.workday.com/hiredscore/en-us/workday-hiredscore/hiredscore-release-notes/2026/august/wednesday--5th-august.html.html
- Ashby global auto-reject rules: https://docs.ashbyhq.com/global-application-questions-and-global-auto-reject-rules
- Ashby AI-Assisted Application Review: https://docs.ashbyhq.com/ai-assisted-application-review
- Ashby, "Reviewing 1500 resumes in 6 hours": https://www.ashbyhq.com/blog/recruiting/ai-assisted-application-review-in-practice
- Ashby referrals report: https://www.ashbyhq.com/talent-trends-report/reports/referrals
- Lever AI innovations: https://www.lever.co/blog/levers-ai-innovations-are-here
- SmartRecruiters AI whitepaper: https://ta.smartrecruiters.com/rs/664-NIC-529/images/SmartRecruiters-AI-Whitepaper.pdf?version=1
- Comeet screening: https://www.comeet.com/screen
- Gem 2025 benchmarks: https://www.gem.com/blog/10-takeaways-from-the-2025-recruiting-benchmarks-report
- Indeed, salary expectations question: https://www.indeed.com/hire/c/info/salary-expectations-question?co=US

**Studies and surveys**
- Ladders eye-tracking study (2018): https://www.bu.edu/com/files/2018/10/TheLadders-EyeTracking-StudyC2.pdf
- interviewing.io, "Are recruiters better than a coin flip": https://interviewing.io/blog/are-recruiters-better-than-a-coin-flip-at-judging-resumes
- interviewing.io, "Resumes suck, here's the data": https://interviewing.io/blog/resumes-suck-heres-the-data
- interviewing.io, "How to get in the door": https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-part-1
- Pragmatic Engineer, hiring managers 2025: https://newsletter.pragmaticengineer.com/p/state-of-the-tech-market-in-2025-hiring-managers
- Pragmatic Engineer, reality of tech interviews: https://newsletter.pragmaticengineer.com/p/the-reality-of-tech-interviews
- Resume Genius 2026 Hiring Trends: https://resumegenius.com/blog/job-hunting/hiring-trends-report-2026
- Resume Genius Hiring Insights: https://resumegenius.com/blog/job-hunting/hiring-insights-report
- TopResume AI in hiring survey: https://topresume.com/career-advice/ai-in-hiring-survey
- Insight Global 2025 AI in Hiring: https://insightglobal.com/blog/2025-ai-in-hiring-survey-report/
- Gartner candidate trust and fraud release: https://www.gartner.com/en/newsroom/press-releases/2025-07-31-gartner-survey-shows-just-26-percent-of-job-applicants-trust-ai-will-fairly-evaluate-them
- Columbia, The Value of Hiring through Referrals: https://business.columbia.edu/sites/default/files-efs/pubfiles/25926/Hiring_Referrals.pdf
- Built In, hidden AI prompts in resumes: https://builtin.com/articles/hidden-ai-prompts-in-resume
- CNBC, deepfake applicants: https://www.cnbc.com/2025/07/11/how-deepfake-ai-job-applicants-are-stealing-remote-work.html
- HR Tech Edge on Greenhouse AI report: https://hrtechedge.com/greenhouse-report-exposes-a-hiring-system-in-crisis-ai-hacks-fraud-fears-ghost-jobs-and-collapsing-trust/

**Recruiter and practitioner voices (secondary, lower confidence)**
- LinkedIn recruiter discussion on follow-ups: https://www.linkedin.com/posts/daltonsteve_recruitershiring-managers-i-have-another-activity-7317551767104143364-HJu4
- "How NOT to approach Recruiters": https://www.linkedin.com/pulse/how-approach-recruiters-linkedin-ciaran-joyce
- Easy Apply recruiter view: https://www.linkedin.com/pulse/easy-apply-any-use-gareth-luby--hdrye
- Inside Track, referral decisions: https://insidetrackjobs.com/resources/recruiter-referral-decisions/
- HRLens, asking for a referral: https://www.hrlens.io/articles/how-to-ask-for-a-referral
- AOL, 13 fastest ways to get rejected: https://www.aol.com/finance/hiring-manager-shares-13-fastest-123500661.html
- Foundrole, how recruiters use LinkedIn: https://www.foundrole.com/blog/how-recruiters-use-linkedin
- craresources, getting found by Hiring Assistant 2: https://craresources.com/blog/how-to-get-found-by-hiring-assistant-2/
- HeroHunt LinkedIn Recruiter guide: https://www.herohunt.ai/blog/the-ultimate-linkedin-recruiter-2025-guide/
- ajusta, Workday ATS: https://ajusta.ai/ats/workday
- Pin, sender identity outreach test: https://www.pin.com/blog/sender-identity-outreach-test/
