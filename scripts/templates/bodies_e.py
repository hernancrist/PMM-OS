B = {}

B["discovery-plan"] = dict(
sub="one line on what we need to learn from customers and prospects, from whom, and how",
tldr="2–3 sentences: the decisions this research informs, the methods and sample we chose, and when the findings are due",
desc="2–4 sentences: the research questions, the methods (interviews, surveys, win/loss calls, jobs-to-be-done discovery), who we will talk to, and how the Interview Guide and Customer Insight Synthesis use it",
body="""## Decisions This Research Informs

| Decision | Deliverable that makes it | Stage | What we need to learn |
|----------|---------------------------|-------|-----------------------|
| [e.g. which segment to target first] | [e.g. ICP Definition] | [NN] | [one line] |

## Research Questions

| # | Research question | Why it matters | Hypothesis (to test, not assume) |
|---|-------------------|----------------|----------------------------------|
| RQ1 | [question] | [decision it informs] | [hypothesis, labeled as an assumption] |

## Methods

| Method | Use it for | Sample | Owner | Status |
|--------|------------|--------|-------|--------|
| Customer interviews | [jobs, pains, outcomes, buying process] | [number and profile, or TBD: who decides] | [name] | [Not started / Recruiting / In field / Done] |
| Survey | [how widespread a theme is] | [audience and size, or TBD] | [name] | [status] |
| Win/loss calls | [why deals were won or lost] | [deals and period, or TBD] | [name] | [status] |
| Jobs-to-be-done discovery | [the job, the struggle, the switch moments] | [participants, or TBD] | [name] | [status] |

Remove the methods that do not apply.

## Participants and Recruiting

| Segment or role | Criteria | Target count | Recruiting source | Incentive | Consent recorded |
|-----------------|----------|--------------|-------------------|-----------|------------------|
| [segment or persona] | [criteria] | [n or TBD: who decides] | [CRM list, customer success, panel] | [incentive or None] | [Yes / Pending] |

## Schedule

| Step | Owner | Due | Status |
|------|-------|-----|--------|
| Interview Guide approved | [name] | [YYYY-MM-DD or TBD: who sets it] | [status] |
| Recruiting done | [name] | [YYYY-MM-DD or TBD] | [status] |
| Fieldwork done | [name] | [YYYY-MM-DD or TBD] | [status] |
| Customer Insight Synthesis in review | [name] | [YYYY-MM-DD or TBD] | [status] |

## Evidence Handling

| Rule | How we apply it |
|------|-----------------|
| Quotes | [verbatim only; anonymized unless consent is recorded] |
| Recordings and notes | [where they are stored, who can see them] |
| Counts | [themes are counted only from the sessions held; the synthesis states the number of sources] |

## Risks to the Research

| Risk | Impact (H/M/L) | Mitigation |
|------|----------------|------------|
| [e.g. only happy customers agree to talk] | [H/M/L] | [one line] |
""")

B["interview-guide"] = dict(
sub="one line on the conversation guide researchers use with customers and prospects, and who it is for",
tldr="2–3 sentences: the research questions this guide covers, the audience, and how long a session runs",
desc="2–4 sentences: which research questions from the Discovery Plan each section answers, how to run a session without leading the participant, and how notes feed the Customer Insight Synthesis",
body="""## Session Setup

| Field | Value |
|-------|-------|
| Audience | [segment or persona from the Discovery Plan] |
| Method | [interview / win/loss call / jobs-to-be-done interview] |
| Length | [minutes] |
| Interviewer and note taker | [names] |
| Consent and recording | [how consent is asked and recorded] |

## Opening Script

[Introduction, purpose of the conversation, how long it takes, how the notes are used, the consent question. Plain words; no pitch.]

## Questions

Ask open questions about real past events. Never describe our product before the participant has described their own situation.

### Section 1: Context and role (answers [RQ#])

| # | Question | Follow-up probes | Answers research question |
|---|----------|------------------|---------------------------|
| Q1 | [e.g. "Tell me about the last time you ..."] | [probes] | [RQ#] |

### Section 2: The job and the struggle (answers [RQ#])

| # | Question | Follow-up probes | Answers research question |
|---|----------|------------------|---------------------------|
| Q2 | [question] | [probes] | [RQ#] |

### Section 3: Alternatives and switching (answers [RQ#])

| # | Question | Follow-up probes | Answers research question |
|---|----------|------------------|---------------------------|
| Q3 | [question about what they use today and why] | [probes] | [RQ#] |

### Section 4: Buying process (answers [RQ#])

| # | Question | Follow-up probes | Answers research question |
|---|----------|------------------|---------------------------|
| Q4 | [question about who was involved and what decided it] | [probes] | [RQ#] |

Add or remove sections to match the Discovery Plan.

## Closing Script

[Thank the participant, ask whether they can be contacted again, confirm how quotes are used.]

## Note-Taking Sheet

| Session ID | Date | Segment / role | Key moments (verbatim where possible) | Themes | Follow-up |
|------------|------|----------------|----------------------------------------|--------|-----------|
| [S-01] | [YYYY-MM-DD] | [segment] | [notes] | [theme tags] | [action] |

## Interviewer Rules

1. Ask about what happened, not what they would do.
2. Do not lead, pitch or correct the participant.
3. Write quotes verbatim; mark paraphrase as paraphrase.
4. Record only what was said; an unanswered question stays blank.
""")

B["campaign-brief"] = dict(
sub="one line on the single campaign this brief runs, its goal, its audience and its go-live",
tldr="2–3 sentences: the campaign, the audience and objective, the main call to action, and the go-live decision it needs",
desc="2–4 sentences: which campaign from the Campaign Framework this brief runs end to end, the channels and assets it needs, who does what, and how the Execution Timeline, Content Calendar and Campaign Tracker use it",
body="""## Campaign Summary

| Field | Value | Source |
|-------|-------|--------|
| Campaign name | [name] | — |
| Campaign type | [Email / Paid / Social / Content / Event / Webinar / ABM / PR / Partner / Other] | — |
| From the Campaign Framework | [phase and theme] | [link] |
| Objective and metric | [objective, metric] | [link to KPI Framework] |
| Audience | [segment and personas] | [link] |
| Core message | [from the Messaging House] | [link] |
| Primary call to action | [CTA] | — |
| Go-live | [YYYY-MM-DD or TBD: who sets it] | — |
| Budget | [amount from the budget owner, or TBD: who provides it] | [S#] |

## Channels

| Channel | Role in this campaign | Owner | From the Channel Strategy |
|---------|-----------------------|-------|---------------------------|
| [channel] | [role] | [name] | [link] |

## Assets

| Asset | Format | Channel | Writer | Reviewer | Due | Status |
|-------|--------|---------|--------|----------|-----|--------|
| [asset] | [format] | [channel] | [agent or person] | [name] | [YYYY-MM-DD] | [Not started / In progress / In review / Approved] |

## Plan

| Step | Owner | Due | Depends on | Status |
|------|-------|-----|------------|--------|
| Brief approved | [PMM name] | [date] | — | [status] |
| Assets drafted | [name] | [date] | [step] | [status] |
| Brand Voice and Governance Check passed | [name] | [date] | [step] | [status] |
| Setup in tools (lists, tracking, pages) | [name] | [date] | [step] | [status] |
| Go-live decision | [named decision maker] | [date] | [step] | [Go / No-go / TBD] |
| Go-live | [name] | [date] | [step] | [status] |

## Tracking

| Metric | Where it is measured | Tracking set up | Owner |
|--------|----------------------|-----------------|-------|
| [metric] | [system] | [Yes / No / TBD: who sets it up] | [name] |

## Approvals

| Approval | Approver | Status |
|----------|----------|--------|
| [e.g. brief, copy, legal, budget] | [name] | [Approved / Pending] |

## Risks and Dependencies

| Item | Type (Risk / Dependency) | Owner | Mitigation or due |
|------|--------------------------|-------|-------------------|
| [item] | [type] | [name] | [one line] |
""")

B["social-media-plan"] = dict(
sub="one line on how social media carries the message: which channels, for whom, and how we know it works",
tldr="2–3 sentences: the social objective, the priority channels and audiences, and the content mix we chose",
desc="2–4 sentences: how this plan applies the Channel Strategy and Campaign Framework to social, the voice it takes from the Messaging House, and how the Content Calendar and Campaign Tracker use it",
body="""## Social Objectives

| Objective | Metric | Target | Source |
|-----------|--------|--------|--------|
| [objective] | [metric] | [target or TBD: who sets it] | [link to KPI Framework] |

## Channels

| Channel | Audience there | Role (awareness, engagement, traffic, community, recruiting) | Priority | Owner | Account |
|---------|----------------|---------------------------------------------------------------|----------|-------|---------|
| [channel] | [personas] | [role] | [High / Medium / Low] | [name] | [handle or TBD] |

## Content Pillars

| Pillar | Messaging House pillar | Formats | Share of posts | Example angle (placeholder) |
|--------|------------------------|---------|----------------|-----------------------------|
| [pillar] | [1/2/3] | [post, carousel, video, thread, live] | [percent or TBD] | [angle to fill from approved messaging] |

## Voice on Social

| Do | Do not | Source |
|----|--------|--------|
| [tone rule] | [word or habit to avoid] | [Messaging House foundation] |

## Cadence

| Channel | Posts per week | Best times | Source for timing |
|---------|----------------|------------|-------------------|
| [channel] | [n or TBD] | [times or TBD] | [analytics source, or Assumption: who validates it] |

## Paid Social (if any)

| Channel | Objective | Audience | Budget | Owner |
|---------|-----------|----------|--------|-------|
| [channel] | [objective] | [targeting] | [amount or TBD: who provides it] | [name] |

## Community and Response

| Situation | Who responds | Within | Escalate to |
|-----------|--------------|--------|-------------|
| [question, complaint, press, crisis] | [name or role] | [time] | [name] |

## Measurement

| Metric | Tool | Reported in | Cadence |
|--------|------|-------------|---------|
| [metric] | [tool] | Campaign Tracker | [weekly] |
""")

B["content-calendar"] = dict(
sub="one line on what goes out when, on which channel, and who owns each piece",
tldr="2–3 sentences: the period this calendar covers, the campaigns and channels in it, and what still needs approval",
desc="2–4 sentences: how the calendar schedules the Social Media Plan and the campaign assets against the Execution Timeline, who approves each post, and how the Campaign Tracker records what went live",
body="""## Period and Scope

| Field | Value |
|-------|-------|
| Period | [start date] to [end date] |
| Campaigns covered | [campaign names, linked to their Campaign Briefs] |
| Channels covered | [channels from the Social Media Plan] |
| Calendar owner | [name] |

## Key Dates

| Date | Moment | Source |
|------|--------|--------|
| [YYYY-MM-DD] | [launch day, event, webinar, industry date] | [Execution Timeline or named source] |

## Calendar

| Date | Time | Channel | Campaign | Pillar | Format | Copy (link or draft) | Asset | Owner | Status |
|------|------|---------|----------|--------|--------|----------------------|-------|-------|--------|
| [YYYY-MM-DD] | [time] | [channel] | [campaign] | [pillar] | [format] | [link] | [link] | [name] | [Idea / Drafted / In review / Approved / Scheduled / Live] |

Status words only; the post's results go in the Campaign Tracker, from real data.

## Approval Flow

| Step | Who | Checks |
|------|-----|--------|
| Draft | [Content & Asset Writer or person] | [copy from approved messaging] |
| Voice check | Brand Voice Editor (`brand-voice-editor`) | [tone and words against the Messaging House] |
| Governance Check | Governance Check (`governance-check`) | [claims sourced; no invented data] |
| Approval | [PMM name] | [final yes] |

## Gaps

| Date or slot | What is missing | Who provides it |
|--------------|-----------------|-----------------|
| [slot] | [asset, copy or approval] | [name] |
""")

B["campaign-tracker"] = dict(
sub="one line on the single live view of every campaign: status, owner, dates, budget and results from real data",
tldr="2–3 sentences: how many campaigns are live, which need a decision, and which results are still missing data",
desc="2–4 sentences: the tracker covers every campaign type (email, paid, social, content, events, webinars, ABM, PR, partner); in Claude it is a live page with a shared database that the team updates; results come only from named data sources, and empty results say why",
body="""## Real Form

In Claude this tracker is a live page (an artifact with a shared database): one row per campaign, edited in place by the team and by the Campaign Tracker agent. In Claude Code and Cursor it is this file. The fields are the same in both.

## Campaign Types Covered

| Type | Examples |
|------|----------|
| Email | [newsletters, nurture flows, launch emails] |
| Paid | [search, paid social, display] |
| Social | [organic posts from the Content Calendar] |
| Content | [blog posts, guides, reports] |
| Events | [conferences, field events] |
| Webinars | [live and on-demand] |
| ABM | [target-account programs] |
| PR | [announcements, media outreach] |
| Partner | [co-marketing, marketplace] |

## Tracker

| Campaign | Type | Campaign Brief | Owner | Status | Start | End | Budget (planned) | Budget (spent) | Primary metric | Result | Data source | As of |
|----------|------|----------------|-------|--------|-------|-----|------------------|----------------|----------------|--------|-------------|-------|
| [campaign] | [type] | [link] | [name] | [Planned / In production / Live / Paused / Ended] | [YYYY-MM-DD] | [YYYY-MM-DD] | [amount or TBD: who provides it] | [amount from finance or the ad platform, or Not reported] | [metric from the KPI Framework] | [value from the source, or Not measured: reason] | [system and report name] | [YYYY-MM-DD] |

## Results Rules

1. Every result names its data source and the date it was read. No estimates.
2. A campaign without data shows "Not measured" and the reason (tracking not live, access pending, campaign not started).
3. Budget figures come only from the budget owner, finance or the ad platform.

## Decisions Needed

| Campaign | Decision | Owner | By |
|----------|----------|-------|----|
| [campaign] | [e.g. extend, pause, shift budget] | [name] | [YYYY-MM-DD] |

## Summary for the Results Readout

| Type | Campaigns | Live | Ended | Results with data | Results not measured |
|------|-----------|------|-------|-------------------|----------------------|
| [type] | [count] | [count] | [count] | [count] | [count] |

Counts come from the rows above, never estimated.
""")
