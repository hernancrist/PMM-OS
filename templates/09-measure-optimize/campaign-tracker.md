# [Initiative name] — Campaign Tracker

**[Subtitle: one line on the single live view of every campaign: status, owner, dates, budget and results from real data]**

| Initiative | Stage | Owner | Status | Last updated |
|------------|-------|-------|--------|--------------|
| [Initiative name] | 09 Measure & Optimize | [PMM name] · Campaign Tracker (`campaign-tracker`) | In progress / In review / Approved / Published | [YYYY-MM-DD] |

> **TL;DR:** [2–3 sentences: how many campaigns are live, which need a decision, and which results are still missing data]

## Description
[2–4 sentences: the tracker covers every campaign type (email, paid, social, video, content, events, webinars, ABM, PR, partner); in Claude it is a live page with a shared database that the team updates; results come only from named data sources, and empty results say why.]
Objectives and success criteria: see the [Initiative Brief](../01-intake-alignment/initiative-brief.md).

**Contributors:** Campaign Manager (`campaign-manager`), Social Media Marketing Manager (`social-media-marketing-manager`), Video Campaign Agent (`video-campaign-agent`)

**Builds on:** [Campaign Brief](../06-gtm-strategy/campaign-brief.md) (06) · [Video Campaign Brief](../06-gtm-strategy/video-campaign-brief.md) (06) · [Content Calendar](../08-launch-activation/content-calendar.md) (08) · [KPI Framework](../09-measure-optimize/kpi-framework.md) (09)

**Informs:** [Results Readout](../09-measure-optimize/results-readout.md) (09)

## Next Action
[One action, one owner.]

---

## Real Form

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

## Open Items
| # | Named TBD | What is missing | Who provides it | Blocks |
|---|-----------|-----------------|-----------------|--------|
| 1 | [TBD: short name] | [what is missing] | [name, role] | [section or downstream deliverable, or Nothing] |

---

## Sources and Assumptions
| # | Claim | Source or assumption | Confidence |
|---|-------|----------------------|------------|
| S1 | [Claim used in this document] | [Source: name, link, date] or [Assumption: why we believe it, who validates it] | High / Medium / Low |

Every factual claim above cites its row here (S1, S2 …) in its Source / Assumption column. Nothing is invented: a missing fact is a named TBD.

## Approval
| Reviewer | Role | Decision | Date |
|----------|------|----------|------|
| Governance Check (`governance-check`) | Check before approval and publishing | Pass / Changes needed: [list them] | [YYYY-MM-DD] |
| [PMM name] | PMM, owner | Approved / Changes requested / Pending | [YYYY-MM-DD] |
| [Other approver named in the Stakeholder Map, if any] | [Role] | Approved / Changes requested / Pending | [YYYY-MM-DD] |

Nothing in this document is published until the Governance Check has passed and the PMM has approved it. The Publisher (`pmm-publisher`) then publishes it to [Claude docs / Google Docs / Notion / Confluence].
