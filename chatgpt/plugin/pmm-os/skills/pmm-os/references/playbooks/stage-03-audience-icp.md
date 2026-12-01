# Skill: Stage 03 Audience & ICP Playbook

> Segmentation, personas, buying committees, buyer journeys. Output: A clear target audience that shapes value propositions and messaging.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/03-audience-icp/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Segmentation, personas, buying committees, buyer journeys.

## When to Use

- The target customer is unclear, new, or has changed.
- Scenario C (improve sales enablement, path 07 → 03 → 04 → 07) runs this stage second, to connect research to buyer personas.

## Entry Criteria

- [ ] Initiative Brief, Objectives & Success Criteria and Context Gap Assessment are approved.
- [ ] Market Landscape and Customer Insight Synthesis are approved, in progress in parallel, or explicitly deferred. When they are not yet approved, the ICP is marked "with assumptions" and the assumptions are logged.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **ICP Strategist** (`icp-strategist`): Writes the ICP Definition and scores the segments.
2. **Persona Researcher** (`persona-researcher`): Writes the Persona Profiles for the priority segment.
3. **ICP Strategist** (`icp-strategist`): Maps the Buying Committee from the personas.
4. **Buyer Journey Designer** (`buyer-journey-designer`): Designs the Buyer Journey across the committee.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | ICP Definition | ICP Strategist (`icp-strategist`) | — | `references/templates/03-audience-icp/icp-definition.md` |
| 2 | Persona Profiles | Persona Researcher (`persona-researcher`) | Customer Insights Agent | `references/templates/03-audience-icp/persona-profiles.md` |
| 3 | Buying Committee Map | ICP Strategist (`icp-strategist`) | Persona Researcher | `references/templates/03-audience-icp/buying-committee-map.md` |
| 4 | Buyer Journey | Buyer Journey Designer (`buyer-journey-designer`) | Persona Researcher | `references/templates/03-audience-icp/buyer-journey.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- This stage runs in parallel with Stage 02. Typical workstream name: "Audience".
- Buying Committee Map and Buyer Journey can be drafted together once the Persona Profiles are in review.
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] ICP Definition and Persona Profiles are approved.
- [ ] Buying Committee Map and Buyer Journey are approved, or marked deferred or skipped with a reason.
- [ ] Assumptions made while Stage 02 was still running are re-checked against the approved Stage 02 evidence.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** A clear target audience that shapes value propositions and messaging.

**Informs:** [Stage 04 Positioning & Messaging](stage-04-positioning-messaging.md) · [Stage 05 Pricing & Packaging](stage-05-pricing-packaging.md)
