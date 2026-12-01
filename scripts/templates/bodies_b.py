B = {}

B["positioning-statement"] = dict(
sub="one line on the market position we will own and why the right customers will care",
tldr="2–3 sentences: the positioning statement in plain words, the market category we chose, and the alternative we position against",
desc="2–4 sentences: how this positioning was built (the five components below, in order), the evidence behind it, and how messaging, pricing and GTM use it",
body="""## Positioning Components

Work through the components in this order. Each one depends on the one before it.

### 1. Competitive Alternatives

What would target customers do if we did not exist?

| Alternative | Type | Why customers choose it today | Source / Assumption |
|-------------|------|-------------------------------|---------------------|
| [Primary competitive alternative] | [Competitor / Status quo / Manual process / In-house build] | [reason] | [S# or Assumption] |

### 2. Unique Attributes

| Attribute | What it is | Which alternatives lack it | Proof | Source / Assumption |
|-----------|------------|----------------------------|-------|---------------------|
| [capability, feature, expertise or model] | [one line] | [alternatives] | [demo, data, customer result] | [S# or Assumption] |

### 3. Value and Proof

| Unique attribute | Value it enables for the customer | Proof | Source / Assumption |
|------------------|-----------------------------------|-------|---------------------|
| [attribute] | [the benefit in customer terms] | [proof point] | [S# or Assumption] |

### 4. Target Customers (who cares a lot)

| Characteristic | Why it makes them care about our value | ICP link | Source / Assumption |
|----------------|----------------------------------------|----------|---------------------|
| [characteristic] | [reason] | [ICP segment] | [S# or Assumption] |

### 5. Market Category

| Option | Frame (head-to-head in an existing category / subcategory / new category) | Why this frame makes our value obvious | Risk | Chosen? |
|--------|----------------------------------------------------------------------------|----------------------------------------|------|---------|
| [category name] | [frame] | [reason] | [risk] | [Yes / No] |

### 6. Relevant Trends (optional)

| Trend | Why it makes us more relevant now | Source |
|-------|-----------------------------------|--------|
| [trend from the Trend Brief] | [reason] | [S#] |

## Positioning Statement

For [target customer] who [statement of need or opportunity], [product name] is a [market category] that [key value]. Unlike [primary competitive alternative], [product name] [primary differentiator].

## Frames We Considered and Rejected

| Frame | Why we rejected it |
|-------|--------------------|
| [alternative category or target] | [reason] |

## Validation

| Test | With whom | Result | Date | Source |
|------|-----------|--------|------|--------|
| [e.g. customer read-back, sales feedback, message test] | [audience] | [result or TBD: pending] | [YYYY-MM-DD] | [S#] |

## Risks

| Risk | Impact (H/M/L) | Mitigation |
|------|----------------|------------|
| [risk] | [H/M/L] | [one line] |
""")

B["value-proposition-framework"] = dict(
sub="one line on the value we deliver to each priority persona, and the proof behind it",
tldr="2–3 sentences: the core value statement, the persona it is strongest for, and the proof point gap to close",
desc="2–4 sentences: the personas covered (one value proposition per persona or segment), the evidence used, and how the Messaging House and pricing use it",
body="""## Value Proposition: [Persona or segment]

Repeat this section for each priority persona or segment. One segment per pass.

| Part | Content | Source / Assumption |
|------|---------|---------------------|
| Who | [persona or segment and its key characteristics] | [S#] |
| Why (problem / job to be done) | [the core job and the problem in it] | [S#] |
| What before | [how they handle it today and what it costs them] | [S#] |
| How | [how our product solves it: capabilities, not a feature list] | [S# or Assumption] |
| What after | [the improved outcome; what becomes possible] | [S# or Assumption] |
| Alternatives | [what else they could use and why they would choose us instead] | [S#] |

**Value statement:** [1–2 sentences in the customer's language.]

### Fit Check

| Customer job, pain or gain | How we address it (pain reliever / gain creator) | Proof | Source / Assumption |
|----------------------------|--------------------------------------------------|-------|---------------------|
| [job / pain / gain] | [how] | [proof] | [S# or Assumption] |

## Value Ladder

| Feature | Capability | Benefit | Business outcome | Source / Assumption |
|---------|------------|---------|------------------|---------------------|
| [feature] | [what it lets the user do] | [why that matters to them] | [the result for their business] | [S# or Assumption] |

## Proof Point Inventory

| Proof point | Type | Approved for external use? | Source |
|-------------|------|----------------------------|--------|
| [result, quote, data point, third-party validation] | [Customer result / Quote / Data / Analyst / Demo] | [Yes / No / Pending: who approves] | [S#] |

## Assumptions to Test

| Assumption | How to test | Owner |
|------------|-------------|-------|
| [assumption] | [method] | [name] |
""")

B["differentiation-matrix"] = dict(
sub="one line on where we are different, better, at parity or behind, on the criteria buyers use",
tldr="2–3 sentences: our strongest differentiators, the criteria where we are behind, and how we will handle them",
desc="2–4 sentences: the buying criteria used and where they came from, the competitors compared, and how Battlecards and the Messaging House use this",
body="""## Buying Criteria

| Criterion | Why buyers care | Weight (H/M/L) | Source / Assumption |
|-----------|-----------------|----------------|---------------------|
| [criterion buyers use to compare options] | [reason] | [H/M/L] | [S# or Assumption] |

Weights come from customer research or win/loss evidence, not from what we are best at.

## Matrix

Ratings: Strong / Parity / Weak / Not offered / Unknown.

| Criterion | Us | [Competitor A] | [Competitor B] | Status quo | Evidence | Source / Assumption |
|-----------|----|----------------|----------------|------------|----------|---------------------|
| [criterion] | [rating] | [rating] | [rating] | [rating] | [what supports the ratings] | [S# or Assumption] |

## Differentiators

| Differentiator | Type (Unique / Better / Parity) | Matters to (persona) | Proof | Defensibility (H/M/L) | Source / Assumption |
|----------------|---------------------------------|----------------------|-------|-----------------------|---------------------|
| [differentiator] | [type] | [persona] | [proof] | [H/M/L] | [S# or Assumption] |

## Eliminate / Reduce / Raise / Create

| Eliminate | Reduce | Raise | Create |
|-----------|--------|-------|--------|
| [factors the industry takes for granted that we drop] | [factors we offer below the standard] | [factors we offer above the standard] | [factors the industry has never offered] |

## Gaps and How We Handle Them

| Gap (Weak / Not offered) | Impact on deals | How we handle it (reframe, roadmap, partner, concede) | Source / Assumption |
|--------------------------|-----------------|-------------------------------------------------------|---------------------|
| [gap] | [H/M/L] | [approach] | [S# or Assumption] |

## Claims Check

| Claim we want to make | Can we prove it? | Source | Approved by |
|-----------------------|------------------|--------|-------------|
| [claim] | [Yes / Partly / No] | [S#] | [name or Pending] |
""")

B["messaging-house"] = dict(
sub="one line on the single story we tell, the pillars that hold it up, and the proof behind each",
tldr="2–3 sentences: the umbrella message, the three pillars, and the proof point gap to close",
desc="2–4 sentences: how this messaging derives from the Positioning Statement and Value Proposition Framework, who it is for, and how every downstream asset uses it",
body="""## Roof: Umbrella Message

**Umbrella message:** [one sentence: the core promise, derived from the positioning statement]

**Elevator pitch:** [about 30 words a salesperson could say out loud]

## Pillars

| | Pillar 1 | Pillar 2 | Pillar 3 |
|---|----------|----------|----------|
| Pillar name | [name] | [name] | [name] |
| Message | [one sentence] | [one sentence] | [one sentence] |
| Value it carries | [link to value proposition] | [link] | [link] |
| Lead persona | [persona] | [persona] | [persona] |

## Proof Points

| Pillar | Proof point | Type | Approved for external use? | Source / Assumption |
|--------|-------------|------|----------------------------|---------------------|
| [1/2/3] | [proof point] | [Customer result / Quote / Data / Analyst / Demo / Capability] | [Yes / No / Pending: who approves] | [S#] |

A pillar with no approved proof point is an open item.

## Foundation

| Element | Content | Source |
|---------|---------|--------|
| Positioning statement | [copy from the approved Positioning Statement] | [link] |
| Target audience | [ICP and priority personas] | [link] |
| Brand voice and tone | [three words, with one line each] | [brand guidelines link or TBD: who provides it] |

## Message Lengths

| Length | Copy |
|--------|------|
| About 10 words | [tagline-length version] |
| About 25 words | [one-sentence description] |
| About 50 words | [short paragraph] |
| About 100 words | [boilerplate-length paragraph] |

## Words to Use and Avoid

| Use | Avoid | Why |
|-----|-------|-----|
| [word or phrase, ideally customer language] | [word or phrase] | [reason: unclear, overused, legally risky, competitor's term] |

## Message Testing

| Test | Audience | Result | Source |
|------|----------|--------|--------|
| [test] | [audience] | [result or TBD: pending] | [S#] |
""")

B["audience-specific-narratives"] = dict(
sub="one line on how the core story is told to each priority audience",
tldr="2–3 sentences: the audiences covered, which pillar leads for each, and where the narratives differ most",
desc="2–4 sentences: how these narratives adapt the Messaging House (they never change it), the personas and journey stages covered, and how the Pitch Narrative and campaigns use them",
body="""## Narrative Overview

| Audience | Persona / segment | Journey stage | Lead pillar | Priority |
|----------|-------------------|---------------|-------------|----------|
| [audience] | [persona link] | [stage] | [pillar 1/2/3] | [1/2/3] |

## Narrative: [Audience]

Repeat this section for each audience.

| Element | Content | Source / Assumption |
|---------|---------|---------------------|
| The shift (what changed in their world) | [one or two sentences] | [S# or Assumption] |
| What is at stake (who wins and who loses if they do not adapt) | [one or two sentences] | [S# or Assumption] |
| The promised land (the better future) | [one sentence] | [S# or Assumption] |
| Obstacles in the way | [2–3 obstacles] | [S#] |
| How we get them there (pillars, in this audience's terms) | [mapped to pillars] | [Messaging House link] |
| Proof | [approved proof points] | [S#] |
| Call to action | [the next step for this audience] | [Campaign or GTM link] |

**Tone for this audience:** [how the voice shifts: more technical, more financial, more strategic]

**Words that land:** ["verbatim customer language for this audience"] — [S#]

## Industry or Segment Variants

| Variant | What changes | What stays the same |
|---------|--------------|---------------------|
| [industry or segment] | [examples, proof, pains] | [umbrella message and pillars] |

## Consistency Check

| Narrative | Matches the umbrella message? | Uses only approved proof? | Notes |
|-----------|-------------------------------|---------------------------|-------|
| [audience] | [Yes / No: what to fix] | [Yes / No] | [notes] |
""")

B["value-metric-analysis"] = dict(
sub="one line on the unit of value we should charge for and the evidence behind it",
tldr="2–3 sentences: the recommended value metric, why it tracks customer value, and the main willingness-to-pay finding",
desc="2–4 sentences: the value drivers studied, the willingness-to-pay evidence used, and how Packaging Options and the Pricing Rationale use this",
body="""## Value Drivers

| Driver | Customer outcome | How the customer measures it | Source / Assumption |
|--------|------------------|------------------------------|---------------------|
| [driver] | [outcome] | [measure] | [S# or Assumption] |

## Candidate Value Metrics

Score each 1–5.

| Candidate (per [unit]) | Tracks customer value | Easy to understand | Predictable for the buyer | Grows with usage | We can measure it | Total | Notes |
|------------------------|-----------------------|--------------------|---------------------------|------------------|-------------------|-------|-------|
| [candidate metric] | [1–5] | [1–5] | [1–5] | [1–5] | [1–5] | [sum] | [notes] |

## Economic Value Estimate

| Component | Estimate | Method | Source / Assumption |
|-----------|----------|--------|---------------------|
| Reference value (cost of the next best alternative) | [value or TBD: who provides it] | [method] | [S# or Assumption] |
| Positive differentiation value (extra value we create) | [value or TBD] | [method] | [S# or Assumption] |
| Negative differentiation value (where we fall short) | [value or TBD] | [method] | [S# or Assumption] |
| Total economic value | [sum or TBD] | — | — |

Every figure comes from a cited source or a stated assumption the PMM confirms.

## Willingness-to-Pay Evidence

| Segment | Method | Finding | Sample (n) | Source |
|---------|--------|---------|------------|--------|
| [segment] | [Van Westendorp / Gabor-Granger / Conjoint / Interviews / Deal data] | [finding or TBD: study pending] | [n] | [S#] |

## Recommended Value Metric

[The metric and 2–3 sentences on why. Name what would make us change it.]

## Risks

| Risk | Impact (H/M/L) | Mitigation |
|------|----------------|------------|
| [risk] | [H/M/L] | [one line] |
""")

B["packaging-options"] = dict(
sub="one line on the ways we could package the offering and the option we recommend",
tldr="2–3 sentences: the options compared, the recommended one, and the main trade-off",
desc="2–4 sentences: the capabilities and segments considered, how options were compared, and how the Pricing Rationale and Offer Architecture use this",
body="""## Packaging Principles

- [Principle agreed with the PMM, e.g. "Each tier maps to one ICP segment."]

## Capability Inventory

| Capability | Valued most by (segment / persona) | Classification | Source / Assumption |
|------------|------------------------------------|----------------|---------------------|
| [capability] | [segment] | [Leader: drives purchase / Filler: nice to have / Killer: deters some buyers] | [S# or Assumption] |

## Options

### Option A: [structure, e.g. Good-Better-Best tiers]

| Tier or package | Target segment | Included capabilities | Value metric | Limits | Upgrade trigger |
|-----------------|----------------|-----------------------|--------------|--------|-----------------|
| [name] | [segment] | [capabilities] | [metric] | [limits] | [what makes a customer move up] |

### Option B: [structure, e.g. modular core plus add-ons]

| Tier or package | Target segment | Included capabilities | Value metric | Limits | Upgrade trigger |
|-----------------|----------------|-----------------------|--------------|--------|-----------------|
| [name] | [segment] | [capabilities] | [metric] | [limits] | [trigger] |

### Option C: [structure, e.g. usage-based]

| Tier or package | Target segment | Included capabilities | Value metric | Limits | Upgrade trigger |
|-----------------|----------------|-----------------------|--------------|--------|-----------------|
| [name] | [segment] | [capabilities] | [metric] | [limits] | [trigger] |

## Option Comparison

| Criterion | Option A | Option B | Option C | Source / Assumption |
|-----------|----------|----------|----------|---------------------|
| Fit to ICP segments | [H/M/L] | [H/M/L] | [H/M/L] | [S# or Assumption] |
| Simplicity for the buyer | [H/M/L] | [H/M/L] | [H/M/L] | [S# or Assumption] |
| Sales friction | [H/M/L] | [H/M/L] | [H/M/L] | [S# or Assumption] |
| Competitive fit | [H/M/L] | [H/M/L] | [H/M/L] | [S# or Assumption] |
| Operational effort (billing, provisioning) | [H/M/L] | [H/M/L] | [H/M/L] | [S# or Assumption] |

## Fences

| Fence | Keeps apart | How |
|-------|-------------|-----|
| [fence, e.g. a usage limit or capability gate] | [tiers] | [mechanism] |

## Recommendation

[The option and 2–3 sentences on why. The PMM decides.]
""")

B["pricing-rationale"] = dict(
sub="one line on the prices we propose and the reasoning a finance or sales leader needs",
tldr="2–3 sentences: the pricing strategy, the proposed price position against alternatives, and the approvals still needed",
desc="2–4 sentences: the inputs used (value metric, packaging, competitor pricing, willingness to pay, cost data from finance), and who must approve. Price points come from the PMM and the pricing owner, never from the agent",
body="""## Pricing Objective

[Choose one and say why: acquisition / revenue growth / margin / market penetration / other: name it.]

## Pricing Strategy

| Strategy | Chosen? | Why or why not |
|----------|---------|----------------|
| Value-based | [Yes / No] | [reason] |
| Competition-based | [Yes / No] | [reason] |
| Cost-plus | [Yes / No] | [reason] |
| Penetration | [Yes / No] | [reason] |
| Premium (skimming) | [Yes / No] | [reason] |

## Proposed Price Points

| Tier or offer | Price | Value metric | Billing (monthly / annual) | Source / Assumption |
|---------------|-------|--------------|----------------------------|---------------------|
| [tier] | [price from the PMM or pricing owner, or TBD: who sets it] | [metric] | [billing] | [S# or Assumption] |

## Rationale

| Input | Finding | Implication | Source |
|-------|---------|-------------|--------|
| Value metric analysis | [finding] | [implication] | [link] |
| Willingness to pay | [finding] | [implication] | [S#] |
| Competitor pricing | [finding] | [implication] | [S#] |
| Cost to serve | [finding or TBD: finance provides it] | [implication] | [S#] |
| Positioning | [finding] | [implication] | [link] |

## Price Position

| Competitor or alternative | Public price | Date checked | Source | Our position |
|---------------------------|--------------|--------------|--------|--------------|
| [competitor] | [price or "Not public"] | [YYYY-MM-DD] | [S#] | [Premium / Parity / Discount] |

## Discount Policy

| Discount level | Conditions | Who approves |
|----------------|------------|--------------|
| [range] | [conditions] | [role] |

## Scenarios and Risks

| Scenario | What happens | Likelihood (H/M/L) | Response |
|----------|--------------|--------------------|----------|
| [e.g. competitor price cut, low conversion at entry tier] | [impact] | [H/M/L] | [response] |

## Required Approvals

| Approver | Role | Status |
|----------|------|--------|
| [name] | [Finance / Sales leadership / Executive sponsor] | [Pending / Approved] |
""")

B["offer-architecture"] = dict(
sub="one line on every offer a customer can buy, how they fit together, and how customers move between them",
tldr="2–3 sentences: the core offers, the entry offer, and the main expansion path",
desc="2–4 sentences: how this turns the chosen packaging and pricing into concrete offers, and how the GTM Plan, campaigns and sales use it",
body="""## Offer Map

| Offer | Type | Target segment | Price reference | Purpose | Source / Assumption |
|-------|------|----------------|-----------------|---------|---------------------|
| [offer name] | [Core plan / Add-on / Bundle / Trial / Pilot / Promotion / Services] | [segment] | [link to Pricing Rationale row] | [what it is for] | [S# or Assumption] |

## Entry Offers

| Entry offer | Terms | Conversion path | Owner |
|-------------|-------|-----------------|-------|
| [free trial / freemium / pilot / proof of concept] | [length, limits, eligibility] | [how it becomes a paid offer] | [name] |

## Expansion Paths

| From | To | Trigger | Motion (self-serve / sales-assisted) |
|------|----|---------|--------------------------------------|
| [offer] | [offer] | [usage, team growth, need] | [motion] |

## Launch Offers and Promotions

| Offer | Eligibility | Duration | Approved by |
|-------|-------------|----------|-------------|
| [offer] | [who qualifies] | [dates or TBD: who decides] | [name or Pending] |

## Combination Rules

- [What can and cannot be combined, e.g. promotions and discounts]

## Contract Terms

| Term | Standard | Allowed exceptions | Who approves exceptions |
|------|----------|--------------------|-------------------------|
| [billing, commitment, cancellation] | [standard] | [exceptions] | [role] |

## Operational Readiness

| System or team | What must be set up | Owner | Status |
|----------------|---------------------|-------|--------|
| [billing / quoting / website / product provisioning] | [setup] | [name] | [Not started / In progress / Ready] |
""")
