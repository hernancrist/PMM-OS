# Pipeline Overview

> **TL;DR:** PMM OS runs one loop: Context → Intelligence → Strategy → Execution → Measurement → Learning, and learning feeds the next cycle. Ten stages in four layers carry that loop. Each stage reads the approved deliverables of the stages that inform it, so work builds on decisions you already made. You approve at every step.

## The Loop

```mermaid
flowchart LR
  C[Context] --> I[Intelligence] --> S[Strategy] --> E[Execution] --> M[Measurement] --> L[Learning]
  L -->|next cycle| C
```

## Four Layers, Ten Stages

```mermaid
flowchart TD
  S0[Start] --> S01[01 Intake & Alignment]
  S01 --> S02[02 Market Intelligence]
  S01 --> S03[03 Audience & ICP]
  S02 --> S03
  S02 --> S04[04 Positioning & Messaging]
  S03 --> S04
  S03 --> S05[05 Pricing & Packaging]
  S04 --> S05
  S04 --> S06[06 GTM Strategy]
  S05 --> S06
  S05 --> S07[07 Sales Enablement]
  S06 --> S07
  S06 --> S08[08 Launch & Activation]
  S07 --> S08
  S07 --> S09[09 Measure & Optimize]
  S08 --> S09
  S08 --> S10[10 Learn & Refresh]
  S09 --> S10
  S10 -->|next cycle of context| S01
```

| Layer | Stage | Objective | Output | Informs |
|-------|-------|-----------|--------|---------|
| 01 Intelligence | 01 Intake & Alignment | Business objectives, product context, stakeholder alignment | A shared definition of the initiative that frames every downstream decision | 02, 03 |
| | 02 Market Intelligence | Competitive research, market trends, customer insights | Structured evidence that informs audience definition and positioning | 03, 04 |
| | 03 Audience & ICP | Segmentation, personas, buying committees, buyer journeys | A clear target audience that shapes value propositions and messaging | 04, 05 |
| 02 Strategy | 04 Positioning & Messaging | Differentiation, value propositions, messaging architecture | A consistent market narrative that powers GTM planning, sales enablement and launch communications | 05, 06 |
| | 05 Pricing & Packaging | Value-based pricing, offers, packaging strategy | Commercial structure aligned to customer value, ready for GTM planning | 06, 07 |
| | 06 GTM Strategy | Market entry, channels, campaigns, launch planning | An orchestrated plan that sets the scope for enablement and launch | 07, 08 |
| 03 Activation | 07 Sales Enablement | Battlecards, pitch narratives, objection handling, commercial assets | Field-ready materials that carry the narrative into customer conversations | 08, 09 |
| | 08 Launch & Activation | Readiness assessments, execution planning, communications | A coordinated market moment with clear owners and review gates | 09, 10 |
| 04 Optimization | 09 Measure & Optimize | Adoption, pipeline influence, conversion, performance insights | Evidence of what is working, feeding the learning loop | 10 |
| | 10 Learn & Refresh | Market feedback, lessons learned, continuous improvement | Updated knowledge that strengthens the next cycle of intelligence and strategy | 01 (next cycle) |

## Checkpoints

| Checkpoint | What you decide |
|------------|-----------------|
| End of Start | Accept the playback: path, deliverables, workstreams |
| Each deliverable | Approve, or ask for changes |
| Independent Reviewer critique | Fix, accept with a reason, or defer each finding |
| Governance Check (the final gate) | Fix or accept each finding |
| End of each stage | Confirm the exit check |
| Entering 08 | Resolve each open item, or accept the risk |
| Before publishing | Approve the exact publish plan |

## Parallel and Sequential

| Runs in parallel | When |
|------------------|------|
| 02 Market Intelligence + 03 Audience & ICP | Once 01 is done |
| 07 Sales Enablement + 08 Launch & Activation preparation | Once 06 is done |

Everything else runs in order. See [multi-workstream.md](multi-workstream.md).

## Skipping Stages

Any stage can be left off the path in the playback, or later with `settings`. A skipped stage records why. A later stage that needs a skipped stage's deliverable asks for the equivalent source, or marks the gap as a named TBD.

## Resuming

Say "Start PMM OS" or run `/pmm-os:guide`. The Orchestrator reads the board or `progress.yaml`, shows where you are, and continues from the next step.

## Starting the Next Cycle

When 10 is done, the Orchestrator offers to start a new cycle at 01, with the Launch Retrospective, Win/Loss Synthesis and Messaging Refresh Recommendations as context.
