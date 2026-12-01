# Skill: Stage 07 Sales Enablement Playbook

> Battlecards, pitch narratives, objection handling, commercial assets. Output: Field-ready materials that carry the narrative into customer conversations.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/07-sales-enablement/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Battlecards, pitch narratives, objection handling, commercial assets.

## When to Use

- Sellers need new or refreshed materials.
- Scenario C (improve sales enablement, path 07 → 03 → 04 → 07) starts here with the asset audit and returns here for the battlecards.

## Entry Criteria

- [ ] GTM Plan and Launch Tiering are approved (Stage 06), or, for scenario C, the PMM has explicitly deferred Stage 06.
- [ ] Messaging House and Differentiation Matrix are approved (Stage 04). In scenario C the audit runs first; the battlecards wait for the persona-specific messaging from Stages 03 and 04, or the gap is logged and the PMM decides to continue with it as a named TBD.
- [ ] Pricing Rationale is read when it exists (Stage 05).

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **Battlecard Writer** (`battlecard-writer`): Writes the Competitive Battlecards, one card per priority competitor.
2. **Pitch Narrative Designer** (`pitch-narrative-designer`): Writes the Pitch Narrative from the Messaging House and narratives.
3. **Sales Enablement Agent** (`sales-enablement-agent`): Writes the Objection Handling Guide and the Discovery Questions.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | Competitive Battlecards | Battlecard Writer (`battlecard-writer`) | Competitive Intelligence Analyst | `references/templates/07-sales-enablement/competitive-battlecards.md` |
| 2 | Pitch Narrative | Pitch Narrative Designer (`pitch-narrative-designer`) | — | `references/templates/07-sales-enablement/pitch-narrative.md` |
| 3 | Objection Handling Guide | Sales Enablement Agent (`sales-enablement-agent`) | Battlecard Writer | `references/templates/07-sales-enablement/objection-handling-guide.md` |
| 4 | Discovery Questions | Sales Enablement Agent (`sales-enablement-agent`) | — | `references/templates/07-sales-enablement/discovery-questions.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Battlecards, Pitch Narrative and Discovery Questions run in parallel.
- The Objection Handling Guide follows the Battlecards.
- This stage runs in parallel with Stage 08 preparation once Stage 06 is done. Typical workstream name: "Enablement".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] All four deliverables are approved by the PMM, or marked deferred or skipped with a reason.
- [ ] Every battlecard has a last-verified date and an owner.
- [ ] Only approved proof points and cleared claims appear in field materials.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** Field-ready materials that carry the narrative into customer conversations.

**Informs:** [Stage 08 Launch & Activation](stage-08-launch-activation.md) · [Stage 09 Measure & Optimize](stage-09-measure-optimize.md)
