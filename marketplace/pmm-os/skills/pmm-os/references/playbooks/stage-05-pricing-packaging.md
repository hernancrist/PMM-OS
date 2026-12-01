# Skill: Stage 05 Pricing & Packaging Playbook

> Value-based pricing, offers, packaging strategy. Output: Commercial structure aligned to customer value, ready for GTM planning.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/05-pricing-packaging/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Value-based pricing, offers, packaging strategy.

## When to Use

- The initiative sets or changes price, packaging or offers.

## Entry Criteria

- [ ] Positioning Statement and Value Proposition Framework are approved (Stage 04).
- [ ] ICP Definition is approved (Stage 03).
- [ ] The PMM has named who owns pricing decisions (often finance or sales leadership). Price points come from them, never from an agent.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **Value Modeling Agent** (`value-modeling-agent`): Studies value drivers and willingness to pay, and writes the Value Metric Analysis.
2. **Packaging Analyst** (`packaging-analyst`): Builds and compares the Packaging Options.
3. **Pricing Strategist** (`pricing-strategist`): Writes the Pricing Rationale, then the Offer Architecture with the Packaging Analyst.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | Value Metric Analysis | Value Modeling Agent (`value-modeling-agent`) | Pricing Strategist | `references/templates/05-pricing-packaging/value-metric-analysis.md` |
| 2 | Packaging Options | Packaging Analyst (`packaging-analyst`) | — | `references/templates/05-pricing-packaging/packaging-options.md` |
| 3 | Pricing Rationale | Pricing Strategist (`pricing-strategist`) | Value Modeling Agent | `references/templates/05-pricing-packaging/pricing-rationale.md` |
| 4 | Offer Architecture | Pricing Strategist (`pricing-strategist`) | Packaging Analyst | `references/templates/05-pricing-packaging/offer-architecture.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Packaging Options can start once the value metric is recommended, before the Value Metric Analysis is approved.
- Typical workstream name: "Commercial".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] Value Metric Analysis, Packaging Options and Pricing Rationale are approved by the PMM and the named pricing owner.
- [ ] Offer Architecture is approved, or marked deferred or skipped with a reason.
- [ ] When this stage is out of scope, it is marked skipped on the board and Stage 06 notes which offer it assumes.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** Commercial structure aligned to customer value, ready for GTM planning.

**Informs:** [Stage 06 GTM Strategy](stage-06-gtm-strategy.md) · [Stage 07 Sales Enablement](stage-07-sales-enablement.md)
