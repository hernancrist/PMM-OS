# Commands

> **TL;DR:** In Claude Code, every command is `/pmm-os:<command>`. In Claude, Cursor and ChatGPT, say the same thing in plain words ("start positioning", "publish the messaging house") or use a short reply (`board`, `next`, `later`). 40 commands: 12 run the initiative, 6 keep it on track, 12 run PMM work, and 10 run one stage each.

## Short Replies (every platform)

| Reply | Same as |
|-------|---------|
| `board` | `/pmm-os:board` |
| `task <n>` | One task: its deliverable, agent, steps, questions and answers (`task 0` is Start) |
| `stage <nn>` | `/pmm-os:docs --stage <nn>` |
| `docs` | `/pmm-os:docs` |
| `next` | `/pmm-os:next` |
| `later` | Defer the current item as an open item |
| `approve` | Approve the deliverable just shown |
| `connectors` | `/pmm-os:connectors` |
| `settings` | `/pmm-os:settings` |
| `status of <workstream>` | `/pmm-os:workstreams --workstream <name>` |
| `decisions`, `risks`, `dependencies`, `update`, `critique` | The command of the same name |
| `discovery`, `campaign`, `social`, `video-campaign`, `reel-concept`, `reel-script`, `storyboard`, `campaigns`, `deck`, `dashboard`, `assets`, `voice` | The command of the same name |

## Running the Initiative

| Command | What it does | Agents |
|---------|--------------|--------|
| `/pmm-os:new-initiative` | Start a new initiative: Start questions, playback, then the recommended stage path with approval at every deliverable. | `pmm-orchestrator` |
| `/pmm-os:guide` | Start or resume guided mode: the PMM Orchestrator assesses the initiative, finds what is missing, and recommends the next action. | `pmm-orchestrator` |
| `/pmm-os:next` | Do the next recommended step in guided mode. | `pmm-orchestrator` |
| `/pmm-os:status` | Show where the initiative stands: the stages, the deliverables, open items and workstreams. | `pmm-orchestrator` |
| `/pmm-os:board` | Show the PMM OS Board, or open the live board page in Claude. | `board-keeper`, `pmm-orchestrator` |
| `/pmm-os:docs` | List every document in the initiative, under its stage, with its status and link. | `doc-librarian` |
| `/pmm-os:review` | Run Governance Check: map the approval gates, and check a deliverable before approval and publishing. | `governance-check` |
| `/pmm-os:publish` | Publish approved deliverables to Claude docs, Google Docs/Drive, Notion or Confluence, after your approval. | `pmm-publisher`, `governance-check` |
| `/pmm-os:handover` | Write the handover for the next session or workstream: where it stands, what is verified, open items, one next action. | `workstream-coordinator` |
| `/pmm-os:cleanup` | Clean version history out of deliverables and published pages so they show the current state only. | `doc-librarian`, `pmm-publisher` |
| `/pmm-os:connectors` | Show what PMM OS is connected to, and what happens without each connector; walks you through connecting one. | `connector-setup-guide` |
| `/pmm-os:settings` | Show and change the initiative's settings: publishing destination, approvers, stage path, workstreams. | `pmm-orchestrator` |

## Keeping It on Track

| Command | What it does | Agents |
|---------|--------------|--------|
| `/pmm-os:workstreams` | List the initiative's workstreams with owner, stage, status and next step, or split the work into named workstreams across chats or people. | `workstream-coordinator` |
| `/pmm-os:decisions` | Show the decision log and the open items (TBDs and assumptions), with owners and the stage to revisit each by; settle the ones due now. | `decision-logger` |
| `/pmm-os:risks` | Show and update the launch and GTM risk register: each risk with owner, likelihood, impact and mitigation. | `risk-manager` |
| `/pmm-os:dependencies` | Show and update what the initiative needs from other teams (Product, Sales, Customer Success, Legal): what, from whom, by when, and what it blocks. | `dependency-tracker` |
| `/pmm-os:update` | Write a short status update for leadership or stakeholders from the PMM OS Board: status, approvals, decisions needed, top risks. Not launch comms. | `stakeholder-update-writer` |
| `/pmm-os:critique` | Get a fresh-eyes critique of a draft before you review it: read cold against the deliverables it builds on and its template's quality bar. Governance Check stays the final gate. | `independent-reviewer` |

## PMM Work

| Command | What it does | Agents |
|---------|--------------|--------|
| `/pmm-os:discovery` | Plan customer discovery: interviews, surveys, win/loss calls and jobs-to-be-done research. Writes the Discovery Plan and the Interview Guide. | `discovery-researcher` |
| `/pmm-os:campaign` | Run one campaign end to end: write its Campaign Brief, line up assets, owners, approvals and tracking, and bring the go-live decision to its decision maker. | `campaign-manager` |
| `/pmm-os:social` | Plan social media: the Social Media Plan (objectives, channels, pillars, cadence) and the Content Calendar, with posts drafted from the Messaging House. | `social-media-marketing-manager` |
| `/pmm-os:video-campaign` | Plan a commercial video campaign: the Video Campaign Brief (objective, audience, core message, offer, CTA, channels and formats, budget, KPIs, claims check), then the concept, script and storyboard. | `video-campaign-agent` |
| `/pmm-os:reel-concept` | Write the Video Reel Concept: two or three creative routes with hook, big idea, visual style, tone, mood and reference notes, and why each fits the positioning. The PMM picks one. | `video-campaign-agent` |
| `/pmm-os:reel-script` | Write the Video Reel Script for the chosen route: timed hook, beats, voice-over, supers, b-roll, music and end card, in 15s, 30s and 60s versions and 9:16 and 16:9 cuts. | `video-campaign-agent` |
| `/pmm-os:storyboard` | Lay out the Storyboard & Cut-Down Plan: the scene-by-scene storyboard and shot list, then every cut-down with its platform, aspect ratio, length, captions and safe zones. | `video-campaign-agent` |
| `/pmm-os:campaigns` | Show and update the live Campaign Tracker: every campaign of every type with its status, owner, dates, budget and results from real data. | `campaign-tracker` |
| `/pmm-os:deck` | Build a pitch or launch deck as slides from the approved Pitch Narrative and Messaging House. | `presentation-designer` |
| `/pmm-os:dashboard` | Build or refresh the live performance dashboard from the approved Performance Dashboard Spec and KPI Framework, with real data only. | `dashboard-builder` |
| `/pmm-os:assets` | Write customer-facing marketing assets (landing page copy, emails, one-pagers, social posts) from the approved Messaging House and a Campaign Brief. | `content-asset-writer` |
| `/pmm-os:voice` | Check customer-facing assets against the Messaging House tone, approved words and words to avoid, before Governance Check. | `brand-voice-editor` |

## One Stage at a Time

| Command | Stage | What it does | Agents |
|---------|-------|--------------|--------|
| `/pmm-os:intake` | 01 | Business objectives, product context, stakeholder alignment. | `pmm-orchestrator`, `stakeholder-alignment-lead`, `product-context-analyst`, `governance-check` |
| `/pmm-os:intelligence` | 02 | Competitive research, market trends, customer insights. | `market-research-analyst`, `competitive-intelligence-analyst`, `discovery-researcher`, `customer-insights-agent`, `governance-check` |
| `/pmm-os:audience` | 03 | Segmentation, personas, buying committees, buyer journeys. | `icp-strategist`, `persona-researcher`, `buyer-journey-designer`, `governance-check` |
| `/pmm-os:positioning` | 04 | Differentiation, value propositions, messaging architecture. | `positioning-strategist`, `messaging-architect`, `competitive-intelligence-analyst`, `customer-insights-agent`, `governance-check` |
| `/pmm-os:pricing` | 05 | Value-based pricing, offers, packaging strategy. | `pricing-strategist`, `packaging-analyst`, `value-modeling-agent`, `governance-check` |
| `/pmm-os:gtm` | 06 | Market entry, channels, campaigns, launch planning. | `gtm-strategist`, `channel-planner`, `campaign-architect`, `campaign-manager`, `social-media-marketing-manager`, `video-campaign-agent`, `governance-check` |
| `/pmm-os:enablement` | 07 | Battlecards, pitch narratives, objection handling, commercial assets. | `sales-enablement-agent`, `battlecard-writer`, `pitch-narrative-designer`, `governance-check` |
| `/pmm-os:launch` | 08 | Readiness assessments, execution planning, communications. | `launch-manager`, `readiness-assessor`, `communications-lead`, `social-media-marketing-manager`, `campaign-manager`, `governance-check` |
| `/pmm-os:measure` | 09 | Adoption, pipeline influence, conversion, performance insights. | `performance-analyst`, `experimentation-lead`, `adoption-insights-agent`, `campaign-tracker`, `governance-check` |
| `/pmm-os:learn` | 10 | Market feedback, lessons learned, continuous improvement. | `retrospective-facilitator`, `win-loss-analyst`, `knowledge-curator`, `governance-check` |

Every stage command accepts `--initiative <slug>` and `--deliverable <slug>` (one deliverable only).

## Common Arguments

| Argument | Used by | Meaning |
|----------|---------|---------|
| `--initiative <slug>` | All | Which initiative (defaults to the current one) |
| `--deliverable <slug>` | Stage commands, `review`, `publish`, `critique`, `discovery`, `social`, `video-campaign` | One deliverable, by template slug |
| `--stage <nn>` | `docs`, `review`, `publish`, `critique` | One stage, by number |
| `--compact` | `status`, `board` | The short board for a phone |
| `--workstream <name>` | `status`, `handover`, `workstreams` | One workstream |
| `--dry-run` | `publish`, `cleanup` | Show the plan only; change nothing |
| `--campaign <name>` | `campaign`, `assets`, `video-campaign` | One campaign, by name |

## Rules for Every Command

1. Clear Output style and guided questions are always on
2. Every deliverable waits for your approval
3. Governance Check runs before approval and publishing
4. Nothing is published without your yes on the exact plan

Command files: `references/commands.md#<command>`.
