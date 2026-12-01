B = {}

B["initiative-brief"] = dict(
sub="one line on what this initiative is and the market moment it aims at, for the PMM and stakeholders",
tldr="2–3 sentences: what we are taking to market, for whom, why now, and the stages in scope",
desc="2–4 sentences: what this brief defines, who must agree to it, and what approval unlocks (Stage 02 and Stage 03 can start)",
body="""## Initiative Summary

| Field | Value | Source / Assumption |
|-------|-------|---------------------|
| Initiative type | [New product launch / Repositioning / Sales enablement / Feature launch / Other: name it] | [S# or Assumption] |
| Product or offering | [product or offering name] | [S# or Assumption] |
| Business objective | [the business result this initiative supports, in one line] | [S# or Assumption] |
| Target market (first view) | [the market as stakeholders describe it today; Stage 03 refines it] | [S# or Assumption] |
| Market moment | [the launch, event, competitive move or date driving this, or TBD: who decides] | [S# or Assumption] |
| Requested by | [name, role] | [S#] |

## Why Now

[2–3 sentences: what changed in the market, the product or the business that makes this the right time, and what it costs to wait. Cite a source for every claim.]

## Product Context

| Item | What we know | Source / Assumption |
|------|--------------|---------------------|
| What it does | [plain-language description] | [S# or Assumption] |
| Who it is for | [user and buyer, as known today] | [S# or Assumption] |
| Key capabilities | [3–5 capabilities] | [S# or Assumption] |
| Availability | [GA / Beta / Roadmap / TBD: who confirms] | [S# or Assumption] |
| Known limitations | [what it does not do yet] | [S# or Assumption] |

## Starting Scenario

| Scenario | Chosen? | Recommended stage path |
|----------|---------|------------------------|
| A. Launch a new B2B SaaS product | [Yes / No] | [01 → 02 + 03 → 04 → 05 → 06 → 07 + 08 → 09 → 10] |
| B. Reposition against a new competitor | [Yes / No] | [02 → 04 → 07] |
| C. Improve sales enablement | [Yes / No] | [07 → 03 → 04 → 07] |
| Custom | [Yes / No] | [stages the PMM chooses] |

The path is a recommendation. The PMM can add, skip or defer any stage.

## Scope

| Stage | In scope? | Why |
|-------|-----------|-----|
| 02 Market Intelligence | [Yes / Deferred / No] | [reason] |
| 03 Audience & ICP | [Yes / Deferred / No] | [reason] |
| 04 Positioning & Messaging | [Yes / Deferred / No] | [reason] |
| 05 Pricing & Packaging | [Yes / Deferred / No] | [reason] |
| 06 GTM Strategy | [Yes / Deferred / No] | [reason] |
| 07 Sales Enablement | [Yes / Deferred / No] | [reason] |
| 08 Launch & Activation | [Yes / Deferred / No] | [reason] |
| 09 Measure & Optimize | [Yes / Deferred / No] | [reason] |
| 10 Learn & Refresh | [Yes / Deferred / No] | [reason] |

### Out of Scope
- [Explicit exclusion and why]

## Constraints

| Constraint | Detail | Source / Assumption |
|------------|--------|---------------------|
| Budget | [amount or TBD: who provides it] | [S# or Assumption] |
| Deadline | [date or TBD: who decides] | [S# or Assumption] |
| Brand and legal | [guidelines, regulated claims, approvals needed] | [S# or Assumption] |
| Team and resources | [who is available] | [S# or Assumption] |

## Risks and Unknowns

| Risk or unknown | Impact (H/M/L) | Owner | Next step |
|-----------------|----------------|-------|-----------|
| [risk] | [H/M/L] | [name] | [one action] |

## Previous Cycle Inputs

[If this is a refresh cycle: link the Launch Retrospective, Win/Loss Synthesis and Messaging Refresh Recommendations and list what they ask this cycle to change. Otherwise write "None: first cycle."]
""")

B["objectives-success-criteria"] = dict(
sub="one line on the business and PMM objectives this initiative commits to and how success is judged",
tldr="2–3 sentences: the top objectives, the primary success metric, and who owns measurement",
desc="2–4 sentences: what this document defines, who agreed to the objectives, and how Stage 09 uses it (the KPI Framework turns these criteria into tracked KPIs)",
body="""## Business Objectives

| # | Objective | Business owner | Why it matters | Source / Assumption |
|---|-----------|----------------|----------------|---------------------|
| B1 | [business objective, e.g. a revenue, growth or retention outcome, in the business's own words] | [name, role] | [one line] | [S# or Assumption] |

## PMM Objectives

| # | PMM objective | Supports | Source / Assumption |
|---|---------------|----------|---------------------|
| P1 | [what product marketing must achieve, e.g. awareness, pipeline influence, win rate, adoption] | [B#] | [S# or Assumption] |

## Success Criteria

| Objective | Metric | Baseline | Target | By when | How we measure | Source / Assumption |
|-----------|--------|----------|--------|---------|----------------|---------------------|
| [B# / P#] | [metric] | [value or TBD: who provides it] | [value or TBD: who sets it] | [date or TBD: who decides] | [system, report or method] | [S# or Assumption] |

A missing baseline or target is a named TBD and an open item. It never blocks this document.

## Leading and Lagging Indicators

| Indicator | Type (Leading / Lagging) | Tells us | Linked objective |
|-----------|--------------------------|----------|------------------|
| [indicator] | [Leading / Lagging] | [what an early move in it signals] | [B# / P#] |

## Non-Goals

- [What this initiative is explicitly not trying to achieve]

## Measurement Owners

| Metric | Owner | Data source | Reporting cadence |
|--------|-------|-------------|-------------------|
| [metric] | [name, role] | [system or TBD: who provides access] | [weekly / monthly / at milestones] |

## Definition of Done for the Initiative

- [ ] [A plain sentence a stakeholder can check, e.g. "The primary metric is reported against its target at the agreed date."]
""")

B["stakeholder-map"] = dict(
sub="one line on who has a stake in this initiative, what each needs, and who approves what",
tldr="2–3 sentences: the key decision makers, who must approve which deliverables, and any open alignment risk",
desc="2–4 sentences: what this map covers, how it was built (interviews, org chart, PMM input), and how the review gates in later stages use it",
body="""## Stakeholders

| Name | Role / team | Interest in this initiative | Influence (H/M/L) | Interest (H/M/L) | Stance | Source / Assumption |
|------|-------------|-----------------------------|-------------------|------------------|--------|---------------------|
| [name] | [role, team] | [what they care about here] | [H/M/L] | [H/M/L] | [Champion / Supporter / Neutral / Skeptic / Unknown] | [S# or Assumption] |

## Influence / Interest Grid

| Quadrant | What we do | Stakeholders |
|----------|------------|--------------|
| High influence, high interest | Manage closely | [names] |
| High influence, low interest | Keep satisfied | [names] |
| Low influence, high interest | Keep informed | [names] |
| Low influence, low interest | Monitor | [names] |

## RACI by Stage

| Stage | Responsible | Accountable | Consulted | Informed |
|-------|-------------|-------------|-----------|----------|
| [stage in scope] | [name / agent] | [one name] | [names] | [names] |

AI agents draft. A named person is always Accountable.

## Approvers

| Deliverable or group | Approver | Review window | Source / Assumption |
|----------------------|----------|---------------|---------------------|
| [e.g. Positioning Statement, Pricing Rationale, External Announcement Draft] | [name, role] | [business days or TBD: who sets it] | [S# or Assumption] |

## Alignment Status

| Stakeholder | What they must agree to | Status | Next step |
|-------------|-------------------------|--------|-----------|
| [name] | [decision or deliverable] | [Aligned / Open / Blocked] | [one action, one owner] |

## Communication Plan

| Audience | What they get | Channel | Cadence | Owner |
|----------|---------------|---------|---------|-------|
| [stakeholder group] | [updates, reviews, decisions] | [meeting, email, doc, board] | [cadence] | [name] |

## Open Conflicts

| Conflict | Between | Decision needed | Decider |
|----------|---------|-----------------|---------|
| [conflict] | [names] | [decision] | [name] |
""")

B["context-gap-assessment"] = dict(
sub="one line on what context we already have, what is missing, and what that means for each stage",
tldr="2–3 sentences: the blocking gaps, the assumptions we are proceeding on, and the agents to activate first",
desc="2–4 sentences: what context was reviewed, how gaps were judged, and how the PMM Orchestrator uses this to recommend the next action",
body="""## Context Inventory

| Area | What we have | Source | Freshness (date) | Confidence (H/M/L) |
|------|--------------|--------|------------------|--------------------|
| Product | [docs, demos, roadmap] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Market | [research, reports] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Competitors | [profiles, notes] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Customers | [interviews, surveys, reviews, support data] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| ICP and personas | [existing definitions] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Existing messaging | [website, decks, messaging docs] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Pricing and packaging | [current price book, plans] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Sales feedback | [win/loss notes, call recordings, CRM] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Performance data | [analytics, pipeline, adoption] | [S#] | [YYYY-MM-DD] | [H/M/L] |
| Brand and legal guidelines | [guides, claim rules] | [S#] | [YYYY-MM-DD] | [H/M/L] |

Write "None" where nothing exists. Never fill an area from memory.

## Gaps

| # | Gap | Needed by (deliverable) | Severity | How to fill | Owner | Status |
|---|-----|-------------------------|----------|-------------|-------|--------|
| G1 | [what is missing] | [deliverable name] | [Blocking / Important / Nice to have] | [interview / research / data pull / ask a stakeholder] | [name] | [Open / In progress / Filled / Deferred] |

## Assumptions We Are Proceeding On

| Assumption | Used in | Risk if wrong | How to validate | Owner |
|------------|---------|---------------|-----------------|-------|
| [assumption, stated plainly] | [deliverable] | [H/M/L: what breaks] | [method] | [name] |

## Readiness by Stage

| Stage | Readiness | What is missing |
|-------|-----------|-----------------|
| 02 Market Intelligence | [Ready / Ready with assumptions / Blocked] | [G# list] |
| 03 Audience & ICP | [Ready / Ready with assumptions / Blocked] | [G# list] |
| 04 Positioning & Messaging | [Ready / Ready with assumptions / Blocked] | [G# list] |
| [other stages in scope] | [Ready / Ready with assumptions / Blocked] | [G# list] |

## Recommended Agents

| Order | Agent | Why now | Works on |
|-------|------------|---------|----------|
| 1 | [agent name] | [the gap or deliverable it addresses] | [deliverable] |

The PMM approves which agents are activated.
""")

B["market-landscape"] = dict(
sub="one line on the market we compete in, its size and structure, and what it means for us",
tldr="2–3 sentences: how we define the market, the segments that matter most, and the headline implication for ICP and positioning",
desc="2–4 sentences: the market question this answers, the sources used and their dates, and how Stage 03 and Stage 04 use it",
body="""## Market Definition

| Field | Value | Source / Assumption |
|-------|-------|---------------------|
| Market category | [the category buyers would use to describe this space] | [S# or Assumption] |
| Boundaries | [what is in and out of this market] | [S# or Assumption] |
| Geography | [regions in scope] | [S# or Assumption] |
| Buyer type | [business / consumer / public sector; company size] | [S# or Assumption] |

## Market Size

| Metric | Value | Method (top-down / bottom-up) | Source / Assumption | Date |
|--------|-------|-------------------------------|---------------------|------|
| TAM | [value or TBD: who provides it] | [method] | [S# or Assumption] | [YYYY-MM-DD] |
| SAM | [value or TBD: who provides it] | [method] | [S# or Assumption] | [YYYY-MM-DD] |
| SOM | [value or TBD: who provides it] | [method] | [S# or Assumption] | [YYYY-MM-DD] |

Show the calculation for any bottom-up estimate. A figure with no source is not entered.

## Segments

| Segment | Description | Size | Growth | Fit with our offering (H/M/L) | Source / Assumption |
|---------|-------------|------|--------|-------------------------------|---------------------|
| [segment] | [one line] | [value or TBD] | [value or TBD] | [H/M/L] | [S# or Assumption] |

## Market Structure

| Player type | Players (named only from sources) | Notes | Source / Assumption |
|-------------|-----------------------------------|-------|---------------------|
| Incumbents | [names] | [one line] | [S#] |
| Challengers | [names] | [one line] | [S#] |
| Substitutes and status quo | [manual process, spreadsheets, in-house build, doing nothing] | [one line] | [S# or Assumption] |
| Adjacent players | [names] | [one line] | [S#] |

## Forces Shaping the Market

| Force | Observation | Strength (H/M/L) | Source / Assumption |
|-------|-------------|------------------|---------------------|
| Buyer power | [observation] | [H/M/L] | [S# or Assumption] |
| Supplier power | [observation] | [H/M/L] | [S# or Assumption] |
| Threat of substitutes | [observation] | [H/M/L] | [S# or Assumption] |
| Threat of new entrants | [observation] | [H/M/L] | [S# or Assumption] |
| Competitive rivalry | [observation] | [H/M/L] | [S# or Assumption] |

## How Buyers Buy

| Item | Observation | Source / Assumption |
|------|-------------|---------------------|
| Budget owner | [role] | [S# or Assumption] |
| Typical buying cycle | [length or TBD: who provides it] | [S# or Assumption] |
| Common evaluation criteria | [criteria] | [S# or Assumption] |

## Opportunities and Threats

| Type | Item | Evidence | Source / Assumption |
|------|------|----------|---------------------|
| [Opportunity / Threat] | [item] | [evidence] | [S# or Assumption] |

## Implications

- **For ICP (Stage 03):** [which segments to prioritise and why]
- **For positioning (Stage 04):** [which market frame looks most favourable]

## Limitations

- [Data gaps, old sources, assumptions that could change the picture]
""")

B["competitor-profiles"] = dict(
sub="one line on who we compete with, including the status quo, and how each one plays",
tldr="2–3 sentences: the priority competitors, where each is strongest, and the most important gap in our intelligence",
desc="2–4 sentences: which competitors are covered, the sources used and their dates, and how Positioning, the Differentiation Matrix and Battlecards use this",
body="""## Competitive Set

| Competitor | Type | Why included | Priority (1/2/3) | Source / Assumption |
|------------|------|--------------|------------------|---------------------|
| [Primary competitor] | [Direct / Indirect / Substitute] | [one line] | [1/2/3] | [S#] |
| Status quo | Do nothing / manual / in-house | [what buyers do today instead of buying] | [1/2/3] | [S# or Assumption] |

Only name competitors that appear in a source or that the PMM names.

## Profile: [Competitor name]

Repeat this section for each competitor.

### Snapshot

| Field | Value | Source / Assumption | Date checked |
|-------|-------|---------------------|--------------|
| Positioning (their own words) | [quote from their site or materials, verbatim] | [S#] | [YYYY-MM-DD] |
| Target customer | [who they sell to] | [S# or Assumption] | [YYYY-MM-DD] |
| Market category they claim | [category] | [S#] | [YYYY-MM-DD] |
| Pricing model (public only) | [model and public price, or "Not public"] | [S#] | [YYYY-MM-DD] |
| Key offerings | [products or plans] | [S#] | [YYYY-MM-DD] |
| Go-to-market motion | [product-led / sales-led / partner-led] | [S# or Assumption] | [YYYY-MM-DD] |
| Recent moves | [launches, funding, partnerships, leadership changes] | [S#] | [YYYY-MM-DD] |

### Strengths

| Strength | Evidence | Source / Assumption |
|----------|----------|---------------------|
| [strength] | [evidence] | [S# or Assumption] |

### Weaknesses

| Weakness | Evidence | Source / Assumption |
|----------|----------|---------------------|
| [weakness] | [evidence] | [S# or Assumption] |

### Messaging Themes

- [Theme they repeat, with where it appears (S#)]

### Head-to-Head

| Where they win against us | Where we win against them | Source / Assumption |
|---------------------------|---------------------------|---------------------|
| [situation] | [situation] | [S# or Assumption] |

### Signals to Watch

| Signal | Where to watch | Cadence |
|--------|----------------|---------|
| [e.g. pricing page change, new hire, release] | [source] | [cadence] |

## Intelligence Gaps

| Gap | Why it matters | How to fill | Owner |
|-----|----------------|-------------|-------|
| [what we do not know] | [deliverable affected] | [method] | [name] |
""")

B["customer-insight-synthesis"] = dict(
sub="one line on what customers and prospects told us: their jobs, pains, triggers and words",
tldr="2–3 sentences: the strongest themes, how much evidence backs each, and the biggest open question",
desc="2–4 sentences: the research base (sources, sample, dates), how themes were coded, and how ICP, Personas and Positioning use it",
body="""## Research Base

| Source | Type | Sample (n) | Date range | Link |
|--------|------|------------|------------|------|
| [S#] | [Interviews / Survey / Support tickets / Reviews / Sales calls / Win-loss notes / Product analytics] | [n] | [dates] | [link] |

## Jobs to Be Done

| Job statement | Segment | Evidence count | Source / Assumption |
|---------------|---------|----------------|---------------------|
| When [situation], I want to [motivation], so I can [outcome]. | [segment] | [n of N] | [S#] |

## Pains

| Pain | Severity (H/M/L) | Frequency (n of N) | Representative quote (verbatim) | Source |
|------|------------------|--------------------|---------------------------------|--------|
| [pain] | [H/M/L] | [n of N] | ["exact words from the source"] | [S#, participant ID] |

Quotes are verbatim and traceable. Never write a paraphrase in quotation marks.

## Desired Outcomes

| Outcome | Who wants it | Evidence count | Source |
|---------|--------------|----------------|--------|
| [outcome] | [segment / role] | [n of N] | [S#] |

## Buying Triggers and Barriers

| Type | Item | Evidence count | Source |
|------|------|----------------|--------|
| [Trigger / Barrier] | [event that starts a search, or reason a purchase stalls] | [n of N] | [S#] |

## Customer Language

| Phrase (verbatim) | Context | Source |
|-------------------|---------|--------|
| ["exact phrase"] | [when they say it] | [S#] |

These phrases feed the Messaging House and Audience-Specific Narratives.

## Themes

| Theme | Evidence strength | Supporting items | Implication |
|-------|-------------------|------------------|-------------|
| [theme] | [Strong / Moderate / Weak] | [pain / job / outcome IDs] | [what it means for ICP, positioning or messaging] |

## Contradictions and Open Questions

- [Where sources disagree, or what the research could not answer]
""")

B["trend-brief"] = dict(
sub="one line on the trends shaping this market and what they mean for our strategy",
tldr="2–3 sentences: the trends with the highest impact, whether each is an opportunity or a threat, and the deliverable each affects",
desc="2–4 sentences: the trends covered, the sources used and their dates, and how Positioning uses relevant trends",
body="""## Trends

| Trend | Category | What is happening | Evidence | Source / Assumption | Timeframe | Impact (H/M/L) |
|-------|----------|-------------------|----------|---------------------|-----------|----------------|
| [trend name] | [Technology / Buyer behaviour / Regulatory / Economic / Competitive / Social] | [one line] | [data point or observation] | [S# or Assumption] | [now / 1–2 years / 3+ years] | [H/M/L] |

## Implications

| Trend | What it means for us | Opportunity or threat | Deliverable it affects |
|-------|----------------------|-----------------------|------------------------|
| [trend] | [one line] | [Opportunity / Threat] | [e.g. Positioning Statement, Audience-Specific Narratives, Pricing Rationale] |

## Signals to Watch

| Signal | Where to watch | Cadence | Owner |
|--------|----------------|---------|-------|
| [signal that the trend is speeding up or fading] | [source] | [cadence] | [name] |

## Trends We Are Not Acting On

| Trend | Why not now |
|-------|-------------|
| [trend] | [reason] |
""")

B["icp-definition"] = dict(
sub="one line on the companies we should target first and the ones we should not",
tldr="2–3 sentences: the ICP in one sentence, the priority segment, and the disqualifiers",
desc="2–4 sentences: what this ICP is based on (sources and sample), how segments were scored, and how Personas, Positioning and the GTM Plan use it",
body="""## ICP Statement

[One sentence: "[Company type] in [industry] with [size or attributes] that [trigger or situation] and need [outcome]."]

## Firmographics

| Attribute | Ideal | Acceptable | Exclude | Source / Assumption |
|-----------|-------|------------|---------|---------------------|
| Industry | [industries] | [industries] | [industries] | [S# or Assumption] |
| Company size (employees or revenue) | [range] | [range] | [range] | [S# or Assumption] |
| Geography | [regions] | [regions] | [regions] | [S# or Assumption] |
| Business model | [model] | [model] | [model] | [S# or Assumption] |
| Growth stage | [stage] | [stage] | [stage] | [S# or Assumption] |

## Environment and Technographics

| Attribute | Ideal | Source / Assumption |
|-----------|-------|---------------------|
| [tools, systems or team structure that make us a fit] | [value] | [S# or Assumption] |

## Situational Criteria

| Criterion | What it looks like | Source / Assumption |
|-----------|--------------------|---------------------|
| Trigger events | [event that starts a search] | [S# or Assumption] |
| Pain | [the problem they feel most] | [S# or Assumption] |
| Readiness | [budget, owner, urgency signals] | [S# or Assumption] |

## Segment Prioritisation

Score each 1–5 from evidence. Mark any score without evidence as an assumption.

| Segment | Pain severity | Willingness to pay | Winnability | Strategic value | Reachability | Total | Priority | Source / Assumption |
|---------|---------------|--------------------|-------------|-----------------|--------------|-------|----------|---------------------|
| [segment] | [1–5] | [1–5] | [1–5] | [1–5] | [1–5] | [sum] | [1/2/3] | [S# or Assumption] |

## Disqualifiers

| Disqualifier | Why it is not a fit | Source / Assumption |
|--------------|---------------------|---------------------|
| [attribute] | [reason] | [S# or Assumption] |

## Validation Plan

| Assumption to validate | Method | Owner | Done when |
|------------------------|--------|-------|-----------|
| [assumption] | [interviews / CRM analysis / win-loss review] | [name] | [plain sentence] |
""")

B["persona-profiles"] = dict(
sub="one line on the people we sell to and serve, what they need, and how they decide",
tldr="2–3 sentences: the priority personas, the job each is hired to do, and what each needs to hear",
desc="2–4 sentences: the research behind these personas (sources, sample, dates), how they map to the ICP, and how messaging and enablement use them",
body="""## Persona Summary

| Persona | Role / titles | Buying committee role | Priority | Source / Assumption |
|---------|---------------|-----------------------|----------|---------------------|
| [Persona name] | [titles] | [Decision maker / Champion / User / Influencer] | [1/2/3] | [S#] |

## Persona: [Persona name]

Repeat this section for each persona.

| Field | Detail | Source / Assumption |
|-------|--------|---------------------|
| Role and titles | [titles this persona holds] | [S#] |
| Responsibilities | [what they own] | [S#] |
| Goals | [what success looks like for them] | [S#] |
| Measured on (KPIs) | [metrics they report on] | [S# or Assumption] |
| Jobs to be done | [When … I want to … so I can …] | [S#] |
| Top pains | [3–5 pains] | [S#] |
| Current alternatives | [what they use or do today] | [S#] |
| Information sources | [where they learn: peers, communities, analysts, search] | [S# or Assumption] |
| Decision criteria | [what they weigh] | [S#] |
| Likely objections | [what makes them hesitate] | [S#] |
| What they need to hear | [the message that matters to them] | [S# or Assumption] |
| Words they use | ["verbatim phrases"] | [S#, participant ID] |

**Representative quote:** ["verbatim quote"] — [S#, participant ID]

## Evidence Base

| Persona | Interviews (n) | Other sources | Confidence (H/M/L) |
|---------|----------------|---------------|--------------------|
| [persona] | [n] | [S# list] | [H/M/L] |

## Anti-Personas

| Anti-persona | Why we do not target them |
|--------------|---------------------------|
| [who] | [reason] |
""")

B["buying-committee-map"] = dict(
sub="one line on who takes part in the buying decision, what each person needs, and where deals stall",
tldr="2–3 sentences: who decides, who champions, who can block, and the biggest consensus risk",
desc="2–4 sentences: the sources behind this map (deal reviews, interviews, CRM), the ICP segment it covers, and how narratives, discovery questions and the buyer journey use it",
body="""## Committee Overview

| Role in decision | Persona | Typical titles | Priorities | Top concern | Influence (H/M/L) | Source / Assumption |
|------------------|---------|----------------|------------|-------------|-------------------|---------------------|
| Decision maker | [persona link] | [titles] | [priorities] | [concern] | [H/M/L] | [S# or Assumption] |
| Economic buyer | [persona link] | [titles] | [priorities] | [concern] | [H/M/L] | [S# or Assumption] |
| Champion | [persona link] | [titles] | [priorities] | [concern] | [H/M/L] | [S# or Assumption] |
| Influencer | [persona link] | [titles] | [priorities] | [concern] | [H/M/L] | [S# or Assumption] |
| User | [persona link] | [titles] | [priorities] | [concern] | [H/M/L] | [S# or Assumption] |
| Blocker (e.g. security, legal, IT) | [persona link] | [titles] | [priorities] | [concern] | [H/M/L] | [S# or Assumption] |
| Procurement | [persona link] | [titles] | [priorities] | [concern] | [H/M/L] | [S# or Assumption] |

Remove roles that do not exist for this segment.

## Decision Process

| Step | Who is involved | What they need | Typical duration | Source / Assumption |
|------|-----------------|----------------|------------------|---------------------|
| [e.g. problem agreed, shortlist, evaluation, business case, security review, contract] | [roles] | [information or asset] | [duration or TBD: who provides it] | [S# or Assumption] |

## Consensus Risks

| Risk | Where it shows up | How we reduce it |
|------|-------------------|------------------|
| [where deals stall or reverse] | [step] | [asset, message or play] |

## Content Needs by Role

| Role | Question they ask | Asset that answers it | Exists today? |
|------|-------------------|-----------------------|---------------|
| [role] | [question] | [asset] | [Yes: link / No: gap] |

## Champion Kit

- [What the champion needs to sell internally: business case points, objection answers, proof]
""")

B["buyer-journey"] = dict(
sub="one line on how buyers move from problem to purchase to advocacy, and what they need at each step",
tldr="2–3 sentences: the moments that matter most, the biggest content gaps, and where marketing hands over to sales and success",
desc="2–4 sentences: the personas and segment this journey covers, the sources behind it, and how Channel Strategy, Campaigns and Discovery Questions use it",
body="""## Journey Stages

| Journey stage | Buyer goal | Questions they ask | Who is involved | Channels and touchpoints | Content needed | Barriers | Exit signal | Source / Assumption |
|---------------|------------|--------------------|-----------------|--------------------------|----------------|----------|-------------|---------------------|
| Problem recognition | [goal] | [questions] | [roles] | [channels] | [content] | [barriers] | [signal they move on] | [S# or Assumption] |
| Solution exploration | [goal] | [questions] | [roles] | [channels] | [content] | [barriers] | [signal] | [S# or Assumption] |
| Requirements building | [goal] | [questions] | [roles] | [channels] | [content] | [barriers] | [signal] | [S# or Assumption] |
| Vendor selection | [goal] | [questions] | [roles] | [channels] | [content] | [barriers] | [signal] | [S# or Assumption] |
| Purchase | [goal] | [questions] | [roles] | [channels] | [content] | [barriers] | [signal] | [S# or Assumption] |
| Onboarding and adoption | [goal] | [questions] | [roles] | [channels] | [content] | [barriers] | [signal] | [S# or Assumption] |
| Expansion and advocacy | [goal] | [questions] | [roles] | [channels] | [content] | [barriers] | [signal] | [S# or Assumption] |

Rename or merge stages to match how this segment really buys.

## Moments That Matter

| Moment | Why it matters | What we must get right | Source / Assumption |
|--------|----------------|------------------------|---------------------|
| [moment] | [impact on the decision] | [one line] | [S# or Assumption] |

## Content Gaps

| Gap | Journey stage | Persona | Priority (H/M/L) |
|-----|---------------|---------|------------------|
| [missing content] | [stage] | [persona] | [H/M/L] |

## Handoffs

| From | To | Trigger | What is passed on |
|------|----|---------|-------------------|
| [Marketing / Sales / Customer success] | [team] | [signal] | [context, assets] |
""")
