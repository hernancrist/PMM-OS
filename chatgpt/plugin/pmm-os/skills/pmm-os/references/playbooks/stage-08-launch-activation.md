# Skill: Stage 08 Launch & Activation Playbook

> Readiness assessments, execution planning, communications. Output: A coordinated market moment with clear owners and review gates.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/08-launch-activation/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Readiness assessments, execution planning, communications.

## When to Use

- A launch or market moment is scheduled.

## Entry Criteria

- [ ] Launch Tiering and GTM Plan are approved (Stage 06).
- [ ] Stage 07 deliverables are approved or in progress. Preparation can start in parallel with Stage 07.
- [ ] The PMM has set or named who sets the launch date. Agents never set dates.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **Launch Manager** (`launch-manager`): Builds the Execution Timeline and the review gates.
2. **Readiness Assessor** (`readiness-assessor`): Runs the Launch Readiness Checklist with each area owner.
3. **Communications Lead** (`communications-lead`): Writes the Internal Comms and the External Announcement Draft.
4. **Social Media Marketing Manager** (`social-media-marketing-manager`): Writes the Content Calendar against the Execution Timeline, with posts drafted from the Messaging House.
5. **Campaign Manager** (`campaign-manager`): Takes each campaign through setup, approvals and the go-live decision.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | Launch Readiness Checklist | Readiness Assessor (`readiness-assessor`) | Launch Manager | `references/templates/08-launch-activation/launch-readiness-checklist.md` |
| 2 | Execution Timeline | Launch Manager (`launch-manager`) | — | `references/templates/08-launch-activation/execution-timeline.md` |
| 3 | Internal Comms | Communications Lead (`communications-lead`) | — | `references/templates/08-launch-activation/internal-comms.md` |
| 4 | External Announcement Draft | Communications Lead (`communications-lead`) | — | `references/templates/08-launch-activation/external-announcement-draft.md` |
| 5 | Content Calendar | Social Media Marketing Manager (`social-media-marketing-manager`) | Campaign Manager | `references/templates/08-launch-activation/content-calendar.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Execution Timeline and Launch Readiness Checklist run in parallel.
- Internal Comms and External Announcement Draft run in parallel once the timeline has send dates.
- The Content Calendar runs in parallel with the comms once the timeline has dates.
- Typical workstream name: "Launch".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] Launch Readiness Checklist shows a recorded go / no-go decision by a named person.
- [ ] Execution Timeline, Internal Comms and External Announcement Draft are approved by the PMM.
- [ ] Content Calendar is approved, or marked deferred or skipped with a reason.
- [ ] Every claim in the External Announcement Draft is in its claims register with a source and approval status.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** A coordinated market moment with clear owners and review gates.

**Informs:** [Stage 09 Measure & Optimize](stage-09-measure-optimize.md) · [Stage 10 Learn & Refresh](stage-10-learn-refresh.md)
