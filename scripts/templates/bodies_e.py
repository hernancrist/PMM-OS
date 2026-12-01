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
| Campaign type | [Email / Paid / Social / Video / Content / Event / Webinar / ABM / PR / Partner / Other] | — |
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
desc="2–4 sentences: the tracker covers every campaign type (email, paid, social, video, content, events, webinars, ABM, PR, partner); in Claude it is a live page with a shared database that the team updates; results come only from named data sources, and empty results say why",
body="""## Real Form

In Claude this tracker is a live page (an artifact with a shared database): one row per campaign, edited in place by the team and by the Campaign Tracker agent. In Claude Code and Cursor it is this file. The fields are the same in both.

## Campaign Types Covered

| Type | Examples |
|------|----------|
| Email | [newsletters, nurture flows, launch emails] |
| Paid | [search, paid social, display] |
| Social | [organic posts from the Content Calendar] |
| Video | [TV and connected TV, YouTube pre-roll, paid social video, reels, shorts and TikTok, web hero video] |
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

B["video-campaign-brief"] = dict(
sub="one line on the commercial video campaign: its goal, its audience, the one message it carries and where each video runs",
tldr="2–3 sentences: the video campaign, the audience and objective, the core message and call to action, and the decisions it still needs",
desc="2–4 sentences: which campaign from the Campaign Framework this video work serves, the channels and formats it runs in (TV and connected TV, YouTube pre-roll, paid social, organic reels, shorts and TikTok, web hero video), and how the Video Reel Concept, Video Reel Script and Storyboard & Cut-Down Plan use it",
body="""## Video Campaign Summary

| Field | Value | Source |
|-------|-------|--------|
| Video campaign name | [name] | — |
| From the Campaign Framework | [phase and theme] | [link] |
| Objective and metric | [objective, metric] | [link to KPI Framework] |
| Audience and ICP | [segment and personas] | [link to ICP Definition] |
| Core message | [one line from the Messaging House] | [link] |
| Offer | [offer from the Offer Architecture, or None] | [link] |
| Call to action | [CTA on the end card] | — |
| Go-live | [YYYY-MM-DD or TBD: who sets it] | — |
| Production budget | [amount from the budget owner, or TBD: who provides it] | [S#] |

## Channels and Formats

| Channel | Format | Lengths | Aspect ratio | Role in this campaign | Owner | Spec source |
|---------|--------|---------|--------------|-----------------------|-------|-------------|
| [TV / Connected TV] | [spot] | [15s / 30s] | [16:9] | [role] | [name] | [platform guidance, link and date, or TBD] |
| [YouTube pre-roll] | [skippable / bumper] | [6s / 15s / 30s] | [16:9] | [role] | [name] | [link or TBD] |
| [Paid social] | [in-feed / stories / reels] | [lengths] | [9:16 / 1:1 / 4:5] | [role] | [name] | [link or TBD] |
| [Organic reels, shorts, TikTok] | [short vertical] | [lengths] | [9:16] | [role] | [name] | [link or TBD] |
| [Web hero video] | [autoplay loop or explainer] | [length] | [16:9] | [role] | [name] | — |

Remove the rows this campaign does not use.

## Message Lines the Videos May Use

| Line | Messaging House pillar | Proof point | Source |
|------|------------------------|-------------|--------|
| [line] | [1/2/3] | [proof, or None] | [S#] |

Only these lines appear in voice-over, supers and end cards.

## KPIs

| KPI | Channel | Target | Where it is measured | Source |
|-----|---------|--------|----------------------|--------|
| [e.g. view-through rate, click-through, sign-ups] | [channel] | [target from the KPI Framework, or TBD: who sets it] | [system] | [link] |

No benchmark or view number appears without a named source.

## Production

| Item | Decision | Owner | Status |
|------|----------|-------|--------|
| Made by | [in-house / agency / video tool / TBD] | [name] | [status] |
| Video tool connector | [Connected: tool name / Not connected] | [PMM] | [checked YYYY-MM-DD] |
| Footage, talent and music | [licensed / to clear / TBD: who clears it] | [name] | [status] |

## Governance and Claims Check

| Check | Reviewer | Status |
|-------|----------|--------|
| Every claim sourced in the Messaging House | Governance Check (`governance-check`) | [Pass / Changes needed] |
| Voice and tone | Brand Voice Editor (`brand-voice-editor`) | [Pass / Changes needed] |
| Rights: footage, talent, logos, music | [named person] | [Cleared / Pending] |
| Ad disclosures and platform policies | [named person] | [Cleared / Pending] |
""")

B["video-reel-concept"] = dict(
sub="one line on the creative routes for the video, side by side, and the one the PMM picks",
tldr="2–3 sentences: the routes offered, the route the PMM picked and why it fits the positioning",
desc="2–4 sentences: the two or three concept routes built from the approved Video Campaign Brief and Positioning Statement, how each would open and feel, and how the Video Reel Script uses the chosen route",
body="""## Routes

| | Route 1 | Route 2 | Route 3 (optional) |
|---|---------|---------|--------------------|
| Name | [route name] | [route name] | [route name] |
| Hook (first 3 seconds) | [what the viewer sees and hears] | [hook] | [hook] |
| Big idea | [one sentence] | [one sentence] | [one sentence] |
| Visual style | [e.g. product close-ups, people at work, motion graphics] | [style] | [style] |
| Tone | [from the Messaging House voice] | [tone] | [tone] |
| Mood and reference notes | [references the PMM shared or approved, with links] | [notes] | [notes] |
| Why it fits the positioning | [link to the Positioning Statement line it carries] | [why] | [why] |
| What it needs | [footage, talent, animation, music] | [needs] | [needs] |
| Risk | [one line] | [risk] | [risk] |

## Recommendation

[The route the agent recommends and why, in two sentences. The PMM decides.]

## Decision

| Route picked | Picked by | Date | Notes |
|--------------|-----------|------|-------|
| [Route name, or TBD: who decides] | [PMM name] | [YYYY-MM-DD] | [changes asked for the script] |
""")

B["video-reel-script"] = dict(
sub="one line on the timed script for the chosen route, in every length and aspect ratio the campaign needs",
tldr="2–3 sentences: the route, the versions written (15s, 30s, 60s; 9:16 and 16:9), and what still needs a decision",
desc="2–4 sentences: the script for the route picked in the Video Reel Concept, second by second, using only the message lines approved in the Video Campaign Brief, and how the Storyboard & Cut-Down Plan turns it into scenes and cut-downs",
body="""## Versions

| Version | Length | Aspect ratio | Channel | Status |
|---------|--------|--------------|---------|--------|
| Master | [60s] | [16:9] | [channel] | [Draft / In review / Approved] |
| Cut-down | [30s] | [16:9 and 9:16] | [channel] | [status] |
| Cut-down | [15s] | [9:16] | [channel] | [status] |

## Script: [length] [aspect ratio]

| Time | Beat | Visual (b-roll and shots) | Voice-over | On-screen text and supers | Music and sound | Source |
|------|------|---------------------------|------------|---------------------------|-----------------|--------|
| 0–3s | Hook | [what the viewer sees first] | [line, or none] | [super] | [cue] | [S#] |
| [3–10s] | [Problem] | [shots] | [line] | [super] | [cue] | [S#] |
| [10–20s] | [Product or proof] | [shots] | [line] | [super] | [cue] | [S#] |
| [20–27s] | [Payoff] | [shots] | [line] | [super] | [cue] | [S#] |
| [27–30s] | End card | [logo, CTA, URL] | [CTA line] | [CTA text] | [sting] | — |

Repeat this table for each version. Every voice-over line and super cites a Messaging House line (S#).

## 9:16 and 16:9 Notes

| Version | What changes in vertical | What changes in horizontal |
|---------|--------------------------|----------------------------|
| [version] | [reframing, text position, larger supers] | [wider shots, lower-third supers] |

## Captions and Accessibility

1. Burned-in captions on every social version: [Yes / No / TBD].
2. Caption file for every platform that takes one: [Yes / No / TBD].
3. The message reads with the sound off: [Yes / Changes needed].

## Music, Voice and Rights

| Item | Choice | Licence or release | Cleared by |
|------|--------|--------------------|------------|
| Music | [track or brief for a track] | [licence, or TBD] | [name] |
| Voice-over | [voice or brief] | [release, or TBD] | [name] |
| Talent and footage | [who and what] | [release, or TBD] | [name] |
""")

B["storyboard-cut-down-plan"] = dict(
sub="one line on the scene-by-scene storyboard and shot list, and every cut-down with its platform specs",
tldr="2–3 sentences: how many scenes and shots, which cut-downs go to which platforms, and what production still needs",
desc="2–4 sentences: the storyboard and shot list built from the approved Video Reel Script, the cut-down plan for each platform in the Video Campaign Brief (aspect ratio, length, captions, safe zones), and how the Content Calendar and Campaign Tracker use it",
body="""## Real Form

In Claude this is a Claude page (an artifact): one card per scene, then the shot list and the cut-down table. It is also kept as a Claude doc. In Claude Code and Cursor it is this file. When a video tool is connected and the PMM says yes, the approved storyboard can be sent there as a draft; otherwise it is handed over as this document.

## Storyboard

| Scene | Time | Frame description | Camera and movement | Voice-over | On-screen text | Music and sound | Versions it appears in |
|-------|------|-------------------|---------------------|------------|----------------|-----------------|------------------------|
| 1 | [0–3s] | [what is in the frame] | [e.g. close-up, push in] | [line] | [super] | [cue] | [60s / 30s / 15s] |

## Shot List

| Shot | Scene | Description | Location or source | Talent | Props or assets | Owner | Status |
|------|-------|-------------|--------------------|--------|-----------------|-------|--------|
| [1A] | [1] | [shot] | [studio, location, stock or generated] | [who, release status] | [items] | [name] | [Not started / Shot / Approved] |

## Cut-Down and Platform Spec Plan

| Cut-down | Platform | Placement | Aspect ratio | Length | Captions | Safe zones | Spec source |
|----------|----------|-----------|--------------|--------|----------|------------|-------------|
| [15s vertical] | [platform] | [feed / stories / reels / pre-roll / TV] | [9:16] | [15s] | [burned-in / file / none] | [keep text clear of the platform's interface areas] | [platform guidance, link and date, or TBD] |

Specs come from each platform's own published guidance, with its link and date. A spec without a source is a named TBD.

## Delivery

| Item | Where it goes | Owner | Status |
|------|---------------|-------|--------|
| Video tool draft | [tool name, or Not connected: handed over as documents] | [name] | [Created: link / Not created] |
| Final files | [where the team stores them] | [name] | [status] |
| Content Calendar slots | [link] | Social Media Marketing Manager (`social-media-marketing-manager`) | [status] |
| Campaign Tracker rows | [link] | Campaign Tracker (`campaign-tracker`) | [status] |
""")
