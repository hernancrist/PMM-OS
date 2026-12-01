# Guided Workflow

> **TL;DR:** Say "Start PMM OS" (or run `/pmm-os:guide`). The PMM Orchestrator asks six short Start questions, plays back the plan, then walks you through the stages on your path one deliverable at a time. Each deliverable starts with a few questions, gets drafted, checked and approved by you. Missing information becomes an open item, never a blocker. Nothing is published until you say yes.

## Quick Start

| Platform | How to start |
|----------|--------------|
| Claude | Say "Start PMM OS." |
| ChatGPT | Say "Start PMM OS." |
| Claude Code | `/pmm-os:guide` |
| Cursor | "Read `.claude/agents/pmm-orchestrator.md` and start PMM OS." |

Then:
1. Answer the Start questions (about 5 minutes)
2. Accept the playback
3. Answer each deliverable's questions, review the draft, reply `approve`
4. Reply `next` to keep going, `board` to see where you are

## Start

Six steps, one question each. Tap a choice or type your own answer.

1. **What are you working on?** Launch a New B2B SaaS Product · Reposition Against a New Competitor · Improve Sales Enablement · Something else
2. **What is it?** One or two sentences: the product, who it is for, why now
3. **What do you already have?** Share everything at once: product docs, research, win/loss notes, analytics, current messaging, brand guidelines. "That is all" is a fine answer
4. **Who approves the finished work?** Pick all that apply: you, a product or marketing leader, sales leadership, legal or compliance
5. **Where should finished documents go?** Pick all that apply: Claude docs (default), Google Docs/Drive, Notion, Confluence
6. **Playback.** The Orchestrator says what it understood, the stages it recommends, and the deliverables it will make. You accept it or change it

Nothing is written before you accept the playback.

## Recommended Paths

| Scenario | Path |
|----------|------|
| Launch a New B2B SaaS Product | 01 → 02 + 03 → 04 → 05 → 06 → 07 + 08 → 09 → 10 |
| Reposition Against a New Competitor | 02 → 04 → 07 |
| Improve Sales Enablement | 07 → 03 → 04 → 07 (audit, personas, persona-specific messaging, battlecards) |
| Something else | Recommended after Start step 2 |

Every path is a recommendation. Add, skip or reorder stages in the playback, or later with `settings`.

**Launch a New B2B SaaS Product, step by step:**
1. Assess existing market and product context (PMM Orchestrator)
2. Identify missing ICP and competitive information (ICP Strategist)
3. Recommend AI agents (PMM Orchestrator)
4. Generate a proposed positioning framework (Positioning Strategist)
5. Map the required GTM deliverables (GTM Strategist)
6. Identify human review and approval gates (Governance Check)

**Reposition Against a New Competitor, step by step:**
1. Capture competitor signals (Competitive Intelligence Analyst)
2. Compare against current positioning (Positioning Strategist)
3. Surface customer value evidence (Customer Insights Agent)
4. Propose sharpened differentiation (Messaging Architect)
5. Approve and propagate updates (Governance Check): dependent battlecards and pitch are flagged for refresh

**Improve Sales Enablement, step by step:**
1. Audit existing enablement assets (Sales Enablement Agent)
2. Connect research to buyer personas (Persona Researcher)
3. Generate persona-specific messaging (Messaging Architect)
4. Draft competitive battlecards (Battlecard Writer)
5. Field review and release (Governance Check): sales leadership review, then your approval

## The 10 Stages

| # | Stage | What it produces | Deliverables |
|---|-------|------------------|--------------|
| 01 | Intake & Alignment | A shared definition of the initiative | Initiative Brief, Objectives & Success Criteria, Stakeholder Map, Context Gap Assessment |
| 02 | Market Intelligence | Structured evidence | Market Landscape, Competitor Profiles, Discovery Plan, Interview Guide, Customer Insight Synthesis, Trend Brief |
| 03 | Audience & ICP | A clear target audience | ICP Definition, Persona Profiles, Buying Committee Map, Buyer Journey |
| 04 | Positioning & Messaging | A consistent market narrative | Positioning Statement, Value Proposition Framework, Messaging House, Differentiation Matrix, Audience-Specific Narratives |
| 05 | Pricing & Packaging | Commercial structure aligned to value | Value Metric Analysis, Packaging Options, Pricing Rationale, Offer Architecture |
| 06 | GTM Strategy | An orchestrated plan | GTM Plan, Channel Strategy, Campaign Framework, Launch Tiering, Campaign Brief, Social Media Plan, Video Campaign Brief, Video Reel Concept, Video Reel Script, Storyboard & Cut-Down Plan |
| 07 | Sales Enablement | Field-ready materials | Competitive Battlecards, Pitch Narrative, Objection Handling Guide, Discovery Questions |
| 08 | Launch & Activation | A coordinated market moment | Launch Readiness Checklist, Execution Timeline, Internal Comms, External Announcement Draft, Content Calendar |
| 09 | Measure & Optimize | Evidence of what is working | KPI Framework, Performance Dashboard Spec, Experiment Plan, Campaign Tracker, Results Readout |
| 10 | Learn & Refresh | Updated knowledge for the next cycle | Launch Retrospective, Win/Loss Synthesis, Messaging Refresh Recommendations |

Who does each one: [agents/README.md](agents/README.md).

## How Each Deliverable Works

1. **Questions first.** The agent says how many questions it has (at most 5) and asks them one at a time, with a recommended answer
2. **Draft.** It writes the deliverable from your sources and answers. Every claim has a source or is labeled an assumption. Gaps are named TBDs
3. **Second round.** Up to 5 more questions on what the draft exposed
4. **Check.** Governance Check reviews it: sources, format, consistency, approvers. You decide each finding
5. **Approve.** Reply `approve`. It is marked Approved, and you can publish it

## Missing Information? Keep Going

Reply `later` or "I don't have this yet". The Orchestrator asks what is missing, who can provide it, and which stage to revisit by. It records an open item and moves on. The deliverable is still written, with the gap marked: `TBD: win rate vs [Competitor], Sales Ops provides`.

- Open items show first on the board
- They come back at the stage you chose; you can resolve one any time ("I have it now")
- Entering 08 Launch & Activation, you decide each one: resolve now, or accept the risk

## Parallel Stages

- After 01: 02 Market Intelligence and 03 Audience & ICP can run at the same time
- After 06: 07 Sales Enablement and 08 Launch & Activation preparation can run at the same time

The Orchestrator offers once to split them into named workstreams. See [multi-workstream.md](multi-workstream.md).

## The Board

PMM OS is task based. Task 0 is Start; then each deliverable on your path is one task, numbered in path order and grouped under its stage. Every task runs the same steps: Your answers → Draft → Your review → Governance Check → Approved.

```
[Initiative] · Task 17 of 50 · Messaging House · question 2 of 3
Tasks: 16 approved · 1 in progress · 29 not started · Open items: 2

✓ T0       Start                      6 of 6 questions
✓ T1–T4    01 Intake & Alignment      4 of 4 approved
● T15–T19  04 Positioning & Messaging 2 of 5 · T17 Messaging House
○ T20–T23  05 Pricing & Packaging     0 of 4
```

✓ complete (stage) or approved / published (deliverable) · ● in progress or in review · → next · ○ not started · – skipped

In Claude the board is a live page beside the chat. It shows the task in hand and the question Claude is waiting on. You answer in the chat; the board follows. Elsewhere, reply `board`.

## Short Replies

| Reply | What happens |
|-------|--------------|
| `board` | The whole board |
| `task <n>` | One task: its questions, answers and steps (`task 0` is Start) |
| `stage <nn>` | One stage and its tasks |
| `docs` | Every document with its link |
| `next` | Do the next step |
| `approve` | Approve what was just shown |
| `later` | Defer the current item |
| `connectors` | What is connected |
| `settings` | Destination, approvers, path, workstreams |

## Publishing

When deliverables are approved, reply "publish" or run `/pmm-os:publish`. The Publisher shows a plan (each page, create or update) and waits for your yes. Without a connector, it gives you the file or the text to paste. See [../setup/connectors.md](../setup/connectors.md).

## Saving Progress

| Platform | Where progress lives |
|----------|----------------------|
| Claude | The PMM OS Board page |
| Claude Code, Cursor | `initiatives/<initiative>/progress.yaml` |
| ChatGPT | Ask for the handover at the end of a session; paste it into the next chat |

Reference: `.claude/skills/guided-workflow.md`.
