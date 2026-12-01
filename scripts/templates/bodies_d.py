B = {}

B["launch-readiness-checklist"] = dict(
sub="one line on whether every team is ready to launch, and what still blocks a go decision",
tldr="2–3 sentences: overall readiness, the areas at risk or blocked, and the date of the go / no-go decision",
desc="2–4 sentences: the launch tier this checklist is sized for, how each area's owner confirms readiness, and who makes the go / no-go decision",
body="""## Readiness Summary

| Area | Owner | Status | Notes |
|------|-------|--------|-------|
| Product | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Positioning and messaging | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Pricing and packaging | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Sales enablement | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Customer success and support | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Marketing assets | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Website | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Legal and compliance | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Operations (billing, provisioning) | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Analytics and tracking | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| Internal communications | [name] | [Ready / At risk / Blocked / N/A] | [notes] |
| External communications | [name] | [Ready / At risk / Blocked / N/A] | [notes] |

Remove rows the launch tier does not need.

## Checklist by Area

### [Area name]

Repeat for each area in scope.

- [ ] [A plain sentence the owner can confirm, e.g. "Battlecards for priority competitors are approved and shared with sellers."] — Owner: [name] — Evidence: [link]

## Go / No-Go Criteria

| Criterion | Threshold | Status | Evidence |
|-----------|-----------|--------|----------|
| [criterion] | [what must be true] | [Met / Not met] | [link] |

## Open Risks

| Risk | Impact (H/M/L) | Owner | Mitigation | Blocks launch? |
|------|----------------|-------|------------|----------------|
| [risk] | [H/M/L] | [name] | [one line] | [Yes / No] |

## Go / No-Go Decision

| Decision | Decided by | Date | Conditions |
|----------|------------|------|------------|
| [Go / No-go / Go with conditions] | [name, role] | [YYYY-MM-DD] | [conditions] |
""")

B["execution-timeline"] = dict(
sub="one line on what happens when, who owns it, and which review gates must pass",
tldr="2–3 sentences: the launch date, the critical path, and the next gate",
desc="2–4 sentences: the launch tier this timeline delivers, how dates were set (by the PMM and owners, never by the agent), and how owners report status",
body="""## Key Dates

| Milestone | Date | Owner | Status |
|-----------|------|-------|--------|
| [milestone, e.g. assets approved, sales trained, launch day] | [date from the PMM or TBD: who decides] | [name] | [Not started / On track / At risk / Done] |

## Timeline by Phase

Dates can be written relative to launch day (L-30, L-7, L, L+14) until the launch date is set.

### Pre-launch

| Task | Owner | Start | Due | Depends on | Status |
|------|-------|-------|-----|------------|--------|
| [task] | [name] | [date or L-n] | [date or L-n] | [task] | [status] |

### Launch Day

| Time | Activity | Owner | Channel |
|------|----------|-------|---------|
| [time] | [activity] | [name] | [channel] |

### Post-launch

| Task | Owner | Due | Status |
|------|-------|-----|--------|
| [task, e.g. first results check, follow-up campaign] | [name] | [date or L+n] | [status] |

## Review Gates

| Gate | What is reviewed | Approver | Date | Result |
|------|------------------|----------|------|--------|
| [gate, e.g. messaging sign-off, legal review, Governance Check, go / no-go] | [deliverables] | [name] | [date] | [Pending / Passed / Failed] |

## Critical Path

[The chain of tasks that sets the launch date, in one line per task.]

## Contacts and Escalation

| Area | Contact | Escalate to |
|------|---------|-------------|
| [area] | [name] | [name] |
""")

B["internal-comms"] = dict(
sub="one line on what each internal team needs to know about the launch, and when they hear it",
tldr="2–3 sentences: the audiences, the core announcement, and what each team must do",
desc="2–4 sentences: the internal audiences covered, the core message (from the Messaging House), and the send dates in the Execution Timeline",
body="""## Audiences

| Audience | What they need to know | What they need to do | Channel | Send date | Owner |
|----------|------------------------|----------------------|---------|-----------|-------|
| Executives | [points] | [action] | [channel] | [date or L-n] | [name] |
| Sales | [points] | [action] | [channel] | [date or L-n] | [name] |
| Customer success and support | [points] | [action] | [channel] | [date or L-n] | [name] |
| Product and engineering | [points] | [action] | [channel] | [date or L-n] | [name] |
| Whole company | [points] | [action] | [channel] | [date or L-n] | [name] |

## Core Announcement

**Subject:** [subject line]

[Draft body, in this order: what is launching; why it matters (from the umbrella message); who it is for; what changes for you; where to find assets; who to ask.]

## Team Notes

### Sales
- [What to say, which assets to use (link Pitch Narrative, Battlecards, Objection Handling Guide), any pricing or offer change]

### Customer Success and Support
- [What customers may ask, where answers live, escalation path]

## Internal FAQ

| Question | Answer | Source |
|----------|--------|--------|
| [question] | [answer] | [S# or link] |

## Confidentiality

| Item | Rule |
|------|------|
| Embargo | [until when, or None] |
| What must not be shared externally | [items] |
""")

B["external-announcement-draft"] = dict(
sub="one line on the public announcement: what we are saying, to whom, and in which channels",
tldr="2–3 sentences: the headline, the audience, and the claims that still need approval",
desc="2–4 sentences: the announcement type and channels, how the copy derives from the Messaging House, and who must approve it before the Publisher or the PMM releases it",
body="""## Announcement Type

| Type | Included? | Channel |
|------|-----------|---------|
| [Press release / Blog post / Customer email / Social / In-product / Release notes] | [Yes / No] | [channel] |

## Headline Options

1. [headline built from the umbrella message]
2. [headline]
3. [headline]

**Subheadline:** [one sentence]

## Draft

**[Lead paragraph]** [Who is announcing what, for whom, and why now.]

**[Problem]** [The problem the audience has, in their words.]

**[Solution and value]** [What it is and the value it delivers, by pillar.]

**[Proof]** [Approved proof points only. A customer quote only if it is real and approved; otherwise TBD: who secures it.]

**[Availability and pricing]** [From the Offer Architecture, or "See pricing page".]

**[Call to action]** [Next step for the reader.]

**[Boilerplate]** [Company description from the PMM or brand team.]

## Quotes

| Quote | Speaker | Approved by speaker? |
|-------|---------|----------------------|
| [draft quote for review] | [name, title] | [Yes / Pending] |

Quotes are drafts until the speaker approves them.

## Claims Register

| Claim | Source | Legal approved? |
|-------|--------|-----------------|
| [every factual claim in the draft] | [S#] | [Yes / Pending / No] |

## Channel Versions

| Channel | Version | Length | Owner | Status |
|---------|---------|--------|-------|--------|
| [channel] | [what changes for this channel] | [length] | [name] | [In progress / In review / Approved] |

## Distribution

| Item | Detail |
|------|--------|
| Embargo | [date and time, or None] |
| Spokespeople | [names] |
| Distribution list or outlets | [list or TBD: who provides it] |
""")

B["kpi-framework"] = dict(
sub="one line on the KPIs that show whether this initiative is working, and how each is measured",
tldr="2–3 sentences: the primary outcome metric, the leading indicators, and the biggest data gap",
desc="2–4 sentences: how these KPIs trace to the Objectives & Success Criteria, where the data comes from, and how the dashboard and results readout use them",
body="""## Primary Outcome

| Metric | Linked objective | Baseline | Target | Source |
|--------|------------------|----------|--------|--------|
| [primary metric] | [B# / P# link] | [value or TBD: who provides it] | [value or TBD: who sets it] | [S# or link] |

## KPI Tree

| Level | KPI | Definition | Formula | Data source | Owner | Baseline | Target | Cadence |
|-------|-----|------------|---------|-------------|-------|----------|--------|---------|
| Business outcome | [KPI] | [plain definition] | [formula] | [system] | [name] | [value or TBD] | [value or TBD] | [cadence] |
| PMM outcome | [KPI] | [definition] | [formula] | [system] | [name] | [value or TBD] | [value or TBD] | [cadence] |
| Leading indicator | [KPI] | [definition] | [formula] | [system] | [name] | [value or TBD] | [value or TBD] | [cadence] |
| Activity | [KPI] | [definition] | [formula] | [system] | [name] | [value or TBD] | [value or TBD] | [cadence] |

## KPIs by Area

| Area | KPI | Level |
|------|-----|-------|
| Awareness | [KPI] | [level] |
| Pipeline influence | [KPI] | [level] |
| Conversion | [KPI] | [level] |
| Adoption | [KPI] | [level] |
| Retention and expansion | [KPI] | [level] |
| Sales enablement use | [KPI] | [level] |
| Message resonance | [KPI] | [level] |

Remove areas that are out of scope.

## Attribution Approach

[How influence on pipeline and revenue is counted: first touch, multi-touch, influenced, self-reported. Name its limits.]

## Data Gaps

| KPI | What is missing | Who provides it | Until then |
|-----|-----------------|-----------------|------------|
| [KPI] | [data or access] | [name] | [shown as "Not measured yet"] |
""")

B["performance-dashboard-spec"] = dict(
sub="one line on the dashboard that tracks this initiative: who uses it, what it shows, where the data comes from",
tldr="2–3 sentences: the audience, the decisions it supports, and the metrics that cannot be shown yet",
desc="2–4 sentences: who builds and owns the dashboard, the KPIs it shows (from the KPI Framework), and the data sources it needs",
body="""## Audience and Decisions

| Audience | Decision the dashboard supports | How often they look |
|----------|---------------------------------|---------------------|
| [role] | [decision] | [cadence] |

## Metrics

| Metric (from the KPI Framework) | Visual | Breakdowns | Filters | Refresh | Data source | Owner |
|---------------------------------|--------|------------|---------|---------|-------------|-------|
| [KPI] | [line / bar / number tile / table / funnel] | [segment, channel, persona, region] | [filters] | [daily / weekly] | [system] | [name] |

## Layout

| Section | Contents | Order |
|---------|----------|-------|
| [e.g. Headline outcomes, Funnel, Channels, Adoption, Experiments] | [metrics] | [1..n] |

## Data Sources

| Source system | Fields needed | Owner | Access status |
|---------------|---------------|-------|---------------|
| [CRM / analytics / product data / marketing automation] | [fields] | [name] | [Granted / Requested / TBD: who grants it] |

## Alerts

| Metric | Threshold | Who is alerted | Channel |
|--------|-----------|----------------|---------|
| [KPI] | [threshold] | [name] | [channel] |

## Empty States

| Metric | Why there is no data yet | What the dashboard shows |
|--------|--------------------------|--------------------------|
| [KPI] | [reason, e.g. tracking not live, access pending] | [a note naming the reason; never sample numbers] |

## Access

| Who | Access level |
|-----|--------------|
| [role or group] | [View / Edit] |
""")

B["experiment-plan"] = dict(
sub="one line on the tests we will run to improve results, and how we will decide what to keep",
tldr="2–3 sentences: the priority experiment, its hypothesis, and the metric that decides it",
desc="2–4 sentences: which KPIs these experiments aim to move, how experiments are prioritised, and who calls the result",
body="""## Experiment Backlog

Score Impact, Confidence and Ease 1–10 each.

| ID | Hypothesis (short) | Metric | Impact | Confidence | Ease | Score | Priority |
|----|--------------------|--------|--------|------------|------|-------|----------|
| E1 | [hypothesis] | [KPI] | [1–10] | [1–10] | [1–10] | [sum] | [1/2/3] |

## Experiment: E1 [name]

Repeat for each experiment that is approved to run.

**Hypothesis:** We believe [change] for [audience] will [result] because [evidence: S#]. We will know it worked when [metric] moves [direction] by at least [threshold].

| Field | Value |
|-------|-------|
| Type | [A/B test / Multivariate / Message test / Pricing test / Channel test / Offer test] |
| Variants | [control and variants] |
| Audience and sample | [segment and size] |
| Primary metric | [KPI] |
| Guardrail metrics | [metrics that must not get worse] |
| Minimum detectable effect | [value from the analyst, or TBD: who calculates it] |
| Sample size and duration | [calculated value, or TBD: who calculates it] |
| Success criteria | [plain sentence] |
| Owner | [name] |
| Start and end | [dates or TBD] |

## Decision Rules

| Result | Decision |
|--------|----------|
| Primary metric moves past the threshold and guardrails hold | [Ship / Roll out] |
| No significant change | [Iterate or stop] |
| Guardrail breaks | [Stop] |

## Results Log

| ID | Result | Confidence | Decision | Date | Source |
|----|--------|------------|----------|------|--------|
| [E#] | [result after the test ends] | [level] | [decision] | [date] | [S#] |
""")

B["results-readout"] = dict(
sub="one line on what this initiative achieved against its targets, and what we should do next",
tldr="2–3 sentences: results against the primary target, the biggest win, the biggest miss, and the top recommendation",
desc="2–4 sentences: the period covered, the data sources and their caveats, and how Learn & Refresh uses this readout",
body="""## Headline Results

| KPI | Target | Actual | Variance | Status | Source |
|-----|--------|--------|----------|--------|--------|
| [KPI] | [target] | [actual from the data source] | [difference] | [On track / Off track / Not measured] | [S#] |

A KPI with no data is shown as "Not measured" with the reason. Never estimate it.

## Adoption

| Metric | Actual | Trend | Source |
|--------|--------|-------|--------|
| [adoption metric] | [value] | [up / flat / down] | [S#] |

## Pipeline Influence and Conversion

| Metric | Actual | Comparison (baseline or prior period) | Source |
|--------|--------|---------------------------------------|--------|
| [metric] | [value] | [comparison] | [S#] |

## Experiment Results

| Experiment | Result | Decision | Link |
|------------|--------|----------|------|
| [E#] | [result] | [decision] | [link] |

## What Worked and What Did Not

| Finding | Worked? | Evidence | Source |
|---------|---------|----------|--------|
| [finding] | [Yes / No / Mixed] | [evidence] | [S#] |

## Recommendations

| Insight | Recommendation | Owner | Priority |
|---------|----------------|-------|----------|
| [insight] | [action] | [name] | [H/M/L] |

## Data Caveats

- [Gaps, attribution limits, short time windows, tracking issues]
""")

B["launch-retrospective"] = dict(
sub="one line on what we learned from this launch and what we will change next time",
tldr="2–3 sentences: how the launch did against its goals, the top lesson, and the action items",
desc="2–4 sentences: who took part, the inputs reviewed (Results Readout, timeline, readiness checklist), and where the actions land in the next cycle",
body="""## Retrospective Setup

| Field | Value |
|-------|-------|
| Date | [YYYY-MM-DD] |
| Facilitator | [name] |
| Participants | [names, roles] |
| Inputs reviewed | [links] |

## Goals and Outcomes

| Objective | Target | Result | Source |
|-----------|--------|--------|--------|
| [objective] | [target] | [result] | [link to Results Readout] |

## Start, Stop, Continue

| Start | Stop | Continue |
|-------|------|----------|
| [what we should begin doing] | [what we should stop doing] | [what worked and we keep] |

## What Went Well

| Item | Evidence | Raised by |
|------|----------|-----------|
| [item] | [evidence] | [name or role] |

## What Did Not Go Well

| Item | Evidence | Root cause | Raised by |
|------|----------|------------|-----------|
| [item] | [evidence] | [cause found by asking "why" until it is clear] | [name or role] |

## Action Items

| Action | Owner | Due | Lands in |
|--------|-------|-----|----------|
| [action] | [name] | [date or TBD] | [deliverable or stage in the next cycle] |

## Lessons for the Knowledge Base

- [Lesson stated so a future initiative can reuse it]
""")

B["win-loss-synthesis"] = dict(
sub="one line on why we win, why we lose, and what the patterns tell us",
tldr="2–3 sentences: the top win reason, the top loss reason, and the competitor pattern that matters most",
desc="2–4 sentences: the deals reviewed, the method (interviews, CRM, surveys), the period, and how messaging, battlecards and the next cycle use this",
body="""## Sample

| Field | Value | Source |
|-------|-------|--------|
| Period | [dates] | — |
| Deals reviewed | [n] | [S#] |
| Wins / losses / no decision | [n / n / n] | [S#] |
| Method | [Buyer interviews / CRM analysis / Survey / Seller debriefs] | [S#] |

## Win Reasons

| Reason | Frequency (n of N) | Representative evidence (verbatim) | Source |
|--------|--------------------|------------------------------------|--------|
| [reason] | [n of N] | ["exact words"] | [S#, deal or interview ID] |

## Loss Reasons

| Reason | Lost to | Frequency (n of N) | Representative evidence (verbatim) | Source |
|--------|---------|--------------------|------------------------------------|--------|
| [reason] | [competitor or status quo] | [n of N] | ["exact words"] | [S#] |

## No-Decision Reasons

| Reason | Frequency (n of N) | Source |
|--------|--------------------|--------|
| [reason] | [n of N] | [S#] |

## Competitive Patterns

| Competitor | Win rate against them | Pattern | Source |
|------------|-----------------------|---------|--------|
| [competitor] | [value from CRM, or TBD: who provides it] | [pattern] | [S#] |

## Message and Positioning Signals

| Signal | Resonated / Missed / Confused | Evidence | Source |
|--------|-------------------------------|----------|--------|
| [message, pillar or claim] | [signal] | [evidence] | [S#] |

## Recommendations

| Area | Recommendation | Evidence | Owner |
|------|----------------|----------|-------|
| [Positioning / Messaging / Pricing / Enablement / Product feedback] | [action] | [finding #] | [name] |
""")

B["messaging-refresh-recommendations"] = dict(
sub="one line on what to keep, change or retire in our messaging, based on market feedback",
tldr="2–3 sentences: the messages that worked, the ones to change, and the decision the PMM needs to make",
desc="2–4 sentences: the evidence reviewed (Results Readout, Win/Loss Synthesis, Launch Retrospective), how recommendations were judged, and how Stage 01 of the next cycle picks them up",
body="""## Evidence Reviewed

| Input | What it contributed | Link |
|-------|---------------------|------|
| Results Readout | [summary] | [link] |
| Win/Loss Synthesis | [summary] | [link] |
| Launch Retrospective | [summary] | [link] |
| [Other source] | [summary] | [S#] |

## Message Performance

| Element | Signal | Evidence | Source |
|---------|--------|----------|--------|
| [umbrella message / pillar / proof point / narrative / battlecard point] | [Resonated / Weak / Confusing / Contradicted] | [evidence] | [S#] |

## Recommendations

| # | Change | Element | Proposed change | Evidence | Priority | Owner |
|---|--------|---------|-----------------|----------|----------|-------|
| R1 | [Keep / Revise / Retire / Add] | [element] | [the change, in one line] | [link or S#] | [H/M/L] | [name] |

## Knowledge Base Updates

| Asset | Update | Location | Owner |
|-------|--------|----------|-------|
| [asset] | [update] | [where it lives] | [name] |

## Inputs for the Next Cycle

- [What Stage 01 should pick up: questions to re-open, assumptions to retest, deliverables to refresh]

## Decisions Needed

| Decision | Options | Recommended | Decider |
|----------|---------|-------------|---------|
| [decision] | [options] | [option, with one-line reason] | [PMM name] |
""")
