B = {}

B["gtm-plan"] = dict(
sub="one line on how we will take this offering to market: who, through which motion, with which plays",
tldr="2–3 sentences: the target segment, the go-to-market motion, and the milestones that matter",
desc="2–4 sentences: what this plan orchestrates, the upstream decisions it rests on (ICP, positioning, messaging, offers), and how channels, campaigns, enablement and launch use it",
body="""## GTM Summary

| Field | Value | Source / Assumption |
|-------|-------|---------------------|
| Target segment | [ICP segment link] | [link] |
| Positioning | [one-line positioning, from the approved statement] | [link] |
| Offer | [core offer, from the Offer Architecture] | [link] |
| Motion | [Product-led / Sales-led / Partner-led / Hybrid: describe] | [S# or Assumption] |
| Market entry approach | [beachhead first / land and expand / other: name it] | [S# or Assumption] |
| Launch tier | [link to Launch Tiering] | [link] |

## Objectives

| Objective | Metric | Target | Source |
|-----------|--------|--------|--------|
| [objective from Objectives & Success Criteria] | [metric] | [target or TBD] | [link] |

## Motion by Funnel Stage

| Funnel stage | What happens | Owning team | Key asset |
|--------------|--------------|-------------|-----------|
| Awareness | [plays] | [team] | [asset] |
| Consideration | [plays] | [team] | [asset] |
| Conversion | [plays] | [team] | [asset] |
| Adoption and expansion | [plays] | [team] | [asset] |

## Workstreams

| Workstream | Owner | Key deliverables | Depends on |
|------------|-------|------------------|------------|
| [e.g. Intelligence / Positioning / Enablement / Launch] | [name] | [deliverables] | [dependencies] |

## Channels

[Summary in 2–3 lines. Detail lives in the Channel Strategy.]

## Campaigns

[Summary in 2–3 lines. Detail lives in the Campaign Framework.]

## Sales and Partner Coverage

| Segment | Coverage (self-serve / inside sales / field / partner) | Enablement needed | Source / Assumption |
|---------|--------------------------------------------------------|-------------------|---------------------|
| [segment] | [coverage] | [link to Stage 07 deliverable] | [S# or Assumption] |

## Budget

| Item | Amount | Owner | Source / Assumption |
|------|--------|-------|---------------------|
| [item] | [amount or TBD: who provides it] | [name] | [S# or Assumption] |

## Milestones

| Milestone | Target date | Owner | Depends on |
|-----------|-------------|-------|------------|
| [milestone] | [date from the PMM or TBD: who decides] | [name] | [dependency] |

## Risks and Dependencies

| Risk or dependency | Impact (H/M/L) | Owner | Mitigation |
|--------------------|----------------|-------|------------|
| [item] | [H/M/L] | [name] | [one line] |

## Decisions Needed

| Decision | Options | Decider | Needed by |
|----------|---------|---------|-----------|
| [decision] | [options] | [name] | [date or TBD] |
""")

B["channel-strategy"] = dict(
sub="one line on the channels we will use to reach the ICP and the job each channel does",
tldr="2–3 sentences: the priority channels, the journey stage each serves, and what we are not doing",
desc="2–4 sentences: how channels were chosen (fit to buyer journey, reach, cost, past performance), and how campaigns and the KPI Framework use this",
body="""## Selection Criteria

| Criterion | Why it matters |
|-----------|----------------|
| Reach to the ICP | [one line] |
| Fit with the GTM motion | [one line] |
| Cost and team capacity | [one line] |
| Past performance | [one line, with source] |

## Channel Mix

| Channel | Type | Journey stage it serves | Audience | Objective | Priority | Source / Assumption |
|---------|------|-------------------------|----------|-----------|----------|---------------------|
| [channel] | [Owned / Earned / Paid / Partner / Sales / In-product / Community / Events] | [stage from the Buyer Journey] | [persona] | [objective] | [1/2/3] | [S# or Assumption] |

## Channel Plan

| Channel | Tactics | Content needed | Owner | KPI | Budget |
|---------|---------|----------------|-------|-----|--------|
| [channel] | [tactics] | [assets] | [name] | [metric] | [amount or TBD: who provides it] |

## Partner Channels

| Partner type | Role | Enablement needed | Owner |
|--------------|------|-------------------|-------|
| [resellers, alliances, marketplaces, agencies] | [role] | [enablement] | [name] |

Leave this section out when there are no partner channels.

## Channels We Are Not Using

| Channel | Why not |
|---------|---------|
| [channel] | [reason] |

## Measurement

| Channel | Attribution approach | Data source | Owner |
|---------|----------------------|-------------|-------|
| [channel] | [first touch / multi-touch / self-reported / influenced pipeline] | [system or TBD: who provides access] | [name] |
""")

B["campaign-framework"] = dict(
sub="one line on the campaign that brings the message to market: the idea, the phases and the assets",
tldr="2–3 sentences: the campaign idea, its audience and objective, and the primary call to action",
desc="2–4 sentences: how this campaign uses the Messaging House and narratives, which channels carry it, and how the Execution Timeline and Experiment Plan use it",
body="""## Campaign Concept

| Field | Value | Source |
|-------|-------|--------|
| Working name | [name] | — |
| Big idea | [one sentence] | — |
| Core message | [from the Messaging House] | [link] |
| Audience | [personas and segment] | [link] |
| Objective | [objective and metric] | [link] |
| Primary call to action | [CTA] | — |

## Phases

| Phase | Goal | Tactics | Channels | Assets | Owner |
|-------|------|---------|----------|--------|-------|
| Pre-launch | [goal] | [tactics] | [channels] | [assets] | [name] |
| Launch | [goal] | [tactics] | [channels] | [assets] | [name] |
| Sustain | [goal] | [tactics] | [channels] | [assets] | [name] |
| Amplify | [goal] | [tactics] | [channels] | [assets] | [name] |

## Asset List

| Asset | Format | Audience | Journey stage | Pillar | Owner | Status |
|-------|--------|----------|---------------|--------|-------|--------|
| [asset] | [format] | [persona] | [stage] | [1/2/3] | [name] | [Not started / In progress / In review / Approved] |

## Call-to-Action Ladder

| Journey stage | CTA | Offer it leads to |
|---------------|-----|-------------------|
| [stage] | [CTA] | [offer from the Offer Architecture] |

## Targeting

| Segment or list | Criteria | Size | Source |
|-----------------|----------|------|--------|
| [segment] | [criteria] | [count or TBD: who provides it] | [S#] |

## KPIs

| Metric | Target | Source |
|--------|--------|--------|
| [metric] | [target or TBD: who sets it] | [link to KPI Framework] |

## Creative Brief Inputs

- **Tone:** [from the Messaging House foundation]
- **Mandatory elements:** [legal lines, brand elements]
- **Proof to feature:** [approved proof points only]

## Review Gates

| Gate | Reviewer | What is checked |
|------|----------|-----------------|
| [e.g. copy review, legal review, Governance Check] | [name] | [check] |
""")

B["launch-tiering"] = dict(
sub="one line on how big this launch is and what that tier commits us to",
tldr="2–3 sentences: the assigned tier, the reason, and the activities it includes",
desc="2–4 sentences: the tier criteria used (your organisation's definitions), how this launch scored, and how the Readiness Checklist and Execution Timeline use the tier",
body="""## Tier Criteria

Fill in your organisation's definitions. If none exist, the PMM agrees them here first.

| Criterion | Tier 1 | Tier 2 | Tier 3 |
|-----------|--------|--------|--------|
| Market impact | [e.g. new product or new market] | [e.g. significant new capability] | [e.g. improvement to existing capability] |
| Revenue or strategic impact | [definition] | [definition] | [definition] |
| Customers affected | [definition] | [definition] | [definition] |
| Competitive significance | [definition] | [definition] | [definition] |
| Sales and support change | [definition] | [definition] | [definition] |
| External visibility (press, analysts) | [definition] | [definition] | [definition] |

## Scoring

| Criterion | Tier it matches (1/2/3) | Rationale | Source / Assumption |
|-----------|-------------------------|-----------|---------------------|
| [criterion] | [1/2/3] | [one line] | [S# or Assumption] |

## Assigned Tier

**Tier [1 / 2 / 3]** — [2 sentences on why. The PMM decides.]

## What Each Tier Includes

| Activity | Tier 1 | Tier 2 | Tier 3 | This launch |
|----------|--------|--------|--------|-------------|
| Press release | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Analyst briefings | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Launch event or webinar | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Website update | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Blog post | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Customer email | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| In-product announcement | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Social posts | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Sales training | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Battlecard update | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Support and success briefing | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |
| Release notes | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No / Optional] | [Yes / No] |

## Tier Decision

| Decided by | Date | Notes |
|------------|------|-------|
| [name, role] | [YYYY-MM-DD] | [notes] |
""")

B["competitive-battlecards"] = dict(
sub="one line on how sellers win against each priority competitor, on one card each",
tldr="2–3 sentences: the competitors covered, our strongest reason to win against each, and the landmine sellers should use first",
desc="2–4 sentences: the competitors covered, the sources and verification dates, and how sellers should use the cards. Each card can be published as its own page",
body="""## Card: [Competitor name]

Repeat this card for each priority competitor.

**Last verified:** [YYYY-MM-DD] by [name]

### At a Glance

| Field | Value | Source / Assumption |
|-------|-------|---------------------|
| Their positioning (their words) | ["verbatim from their materials"] | [S#] |
| Who they target | [segment] | [S# or Assumption] |
| Pricing model (public only) | [model or "Not public"] | [S#] |
| Recent moves | [launches, changes] | [S#] |

**Quick dismiss:** [one sentence a seller can say when the competitor comes up]

### Why We Win

| Point | Proof | Source / Assumption |
|-------|-------|---------------------|
| [reason we win, tied to a differentiator] | [approved proof point] | [S#] |

### Why We Lose

| Reason | How to counter | Source / Assumption |
|--------|----------------|---------------------|
| [honest reason we lose] | [counter] | [S# or Assumption] |

### Landmines to Set

| Question to ask the prospect | What it exposes |
|------------------------------|-----------------|
| [question] | [the gap or risk it surfaces in the competitor's approach] |

### Objection Responses

| When they say | Respond with | Proof |
|---------------|--------------|-------|
| ["objection in the prospect's words"] | [response] | [proof point] |

### Traps to Avoid

| What the competitor says about us | How to defuse it |
|-----------------------------------|------------------|
| [claim or landmine they set] | [response] |

### Win Stories

| Customer | Situation | Outcome | Approved for use? | Source |
|----------|-----------|---------|-------------------|--------|
| [real customer, or TBD: none approved yet] | [situation] | [outcome] | [Yes / No / Pending] | [S#] |

### Do Not Say

- [Claims that are not proven or not cleared by legal]
""")

B["pitch-narrative"] = dict(
sub="one line on the story sellers tell in a first meeting, beat by beat",
tldr="2–3 sentences: the change in the world we open with, the promised land, and the ask",
desc="2–4 sentences: how this narrative carries the Messaging House into a conversation, which audiences it is for, and how sellers use the talk track and demo flow",
body="""## Narrative Arc

| Beat | Purpose | Key message | Proof | Speaker notes |
|------|---------|-------------|-------|---------------|
| 1. The big change | Name an undeniable shift in the buyer's world | [message] | [S#] | [notes] |
| 2. Winners and losers | Show what happens to those who adapt and those who do not | [message] | [S#] | [notes] |
| 3. The promised land | Describe the better future, before naming the product | [message] | [S# or Assumption] | [notes] |
| 4. How to get there | Introduce our capabilities as the way past each obstacle | [message mapped to pillars] | [S#] | [notes] |
| 5. Evidence | Prove we can get them there | [approved proof points] | [S#] | [notes] |
| 6. The ask | Agree the next step | [CTA] | — | [notes] |

## Two-Minute Talk Track

[A spoken version of the arc, about 250 words, in plain language.]

## Variants

| Audience | Lead pillar | What changes |
|----------|-------------|--------------|
| [persona or segment] | [pillar] | [examples, proof, emphasis] |

## Demo Flow

| Step | Show | Say | Value it proves |
|------|------|-----|-----------------|
| [n] | [screen or workflow] | [one line] | [pillar or value] |

## Proof Library

| Proof point | Use in beat | Approved for external use? | Source |
|-------------|-------------|----------------------------|--------|
| [proof point] | [beat #] | [Yes / Pending] | [S#] |

## Delivery Notes

- [Timing, questions to pause on, what to skip in a short meeting]
""")

B["objection-handling-guide"] = dict(
sub="one line on the objections sellers hear most and how to answer each one",
tldr="2–3 sentences: the most frequent objections, the category they fall in, and the escalation path for the ones sellers cannot answer",
desc="2–4 sentences: where these objections come from (calls, win/loss, customer research), how responses are structured, and who keeps the guide current",
body="""## Objection Inventory

| # | Objection (customer's words) | Category | Frequency | Root cause | Source |
|---|------------------------------|----------|-----------|------------|--------|
| O1 | ["verbatim objection"] | [Price / Timing / Competitor / Status quo / Capability / Risk and security / Authority] | [H/M/L or n of N] | [what really drives it] | [S#] |

## Responses

Each response follows Listen, Acknowledge, Explore, Respond.

### O1: [short name]

| Step | What to say or do |
|------|-------------------|
| Acknowledge | [one line that shows we heard them] |
| Explore (clarifying question) | [question that finds the real concern] |
| Respond | [answer] |
| Proof | [approved proof point] — [S#] |
| Escalate to | [role, when the answer is not enough] |

Repeat for each objection.

## Price Objections

| Objection | Response | Allowed concession | Approval needed |
|-----------|----------|--------------------|-----------------|
| [objection] | [response tied to value] | [from the discount policy in the Pricing Rationale] | [role] |

## Escalation Path

| Topic | Who to contact | How |
|-------|----------------|-----|
| [security, legal, roadmap, pricing exception] | [role] | [channel] |

## Do Not Say

- [Responses that over-promise, discuss the roadmap without approval, or make unproven claims]
""")

B["discovery-questions"] = dict(
sub="one line on the questions sellers ask to qualify a deal and uncover real need",
tldr="2–3 sentences: the discovery goals, the must-ask questions, and the red flags that mean a deal is not a fit",
desc="2–4 sentences: the personas and journey stages these questions are for, the frameworks used, and how sellers should use them in a first call",
body="""## Discovery Goals

- [What a seller must know by the end of discovery]

## Situation, Problem, Implication, Need-Payoff

| Area | Question | What a good answer reveals | Persona |
|------|----------|----------------------------|---------|
| Situation | [question about their current setup] | [insight] | [persona] |
| Problem | [question about difficulties] | [insight] | [persona] |
| Implication | [question about the cost or impact of the problem] | [insight] | [persona] |
| Need-payoff | [question about the value of solving it] | [insight] | [persona] |

## Qualification

| Element | Question | What we learn |
|---------|----------|---------------|
| Metrics | [question] | [the measurable outcome they want] |
| Economic buyer | [question] | [who controls the budget] |
| Decision criteria | [question] | [how they will judge options] |
| Decision process | [question] | [steps and people involved] |
| Paper process | [question] | [procurement, legal, security steps] |
| Identified pain | [question] | [the pain driving urgency] |
| Champion | [question] | [who will sell this internally] |
| Competition | [question] | [alternatives being considered, including doing nothing] |

## Questions by Persona

| Persona | Question | Why ask it |
|---------|----------|------------|
| [persona] | [question] | [reason, tied to their goals or pains] |

## Red Flags

| Signal | What it means | What to do |
|--------|---------------|------------|
| [signal] | [disqualifier or risk, tied to the ICP] | [action] |

## Next-Step Questions

- [Question that secures a concrete next step]
""")
