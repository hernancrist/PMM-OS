# Agents

> **TL;DR:** PMM OS has 49 agents: 29 stage agents, 5 PMM work agents and 15 system agents. The PMM Orchestrator guides you and activates the right agents for each stage. Each agent asks its questions before it writes, and every deliverable waits for your approval.

Every deliverable has exactly one owner, listed here and in the template header. Agent files: `.claude/agents/<slug>.md` (Claude Code), `.cursor/agents/<slug>.md` (Cursor). In Claude and ChatGPT, ask for an agent by name: "Act as the Battlecard Writer."

## By Stage

### 01 Intake & Alignment

| Agent | Slug | Owns |
|-------|------|------|
| PMM Orchestrator | `pmm-orchestrator` | Guided Mode across all stages; Context Gap Assessment |
| Stakeholder Alignment Lead | `stakeholder-alignment-lead` | Objectives & Success Criteria, Stakeholder Map |
| Product Context Analyst | `product-context-analyst` | Initiative Brief |

### 02 Market Intelligence

| Agent | Slug | Owns |
|-------|------|------|
| Market Research Analyst | `market-research-analyst` | Market Landscape, Trend Brief |
| Competitive Intelligence Analyst | `competitive-intelligence-analyst` | The competitive analysis: Competitor Profiles; contributes to the Positioning Statement, Differentiation Matrix, Messaging House and Audience-Specific Narratives in 04 |
| Discovery Researcher (PMM work agent) | `discovery-researcher` | Discovery Plan, Interview Guide: customer interviews, surveys, win/loss calls, jobs-to-be-done discovery; contributes to the Customer Insight Synthesis |
| Customer Insights Agent | `customer-insights-agent` | Customer Insight Synthesis; contributes to the Discovery Plan; contributes to the Positioning Statement, Value Proposition Framework, Messaging House and Audience-Specific Narratives in 04 |

### 03 Audience & ICP

| Agent | Slug | Owns |
|-------|------|------|
| ICP Strategist | `icp-strategist` | ICP Definition, Buying Committee Map |
| Persona Researcher | `persona-researcher` | Persona Profiles; contributes to the Buying Committee Map |
| Buyer Journey Designer | `buyer-journey-designer` | Buyer Journey |

### 04 Positioning & Messaging

| Agent | Slug | Owns |
|-------|------|------|
| Positioning Strategist | `positioning-strategist` | Positioning Statement, Value Proposition Framework, Differentiation Matrix |
| Messaging Architect | `messaging-architect` | Messaging House, Audience-Specific Narratives; contributes to the Value Proposition Framework |

Also in this stage: Competitive Intelligence Analyst and Customer Insights Agent (from 02).

### 05 Pricing & Packaging

| Agent | Slug | Owns |
|-------|------|------|
| Pricing Strategist | `pricing-strategist` | Pricing Rationale, Offer Architecture |
| Packaging Analyst | `packaging-analyst` | Packaging Options; contributes to the Offer Architecture |
| Value Modeling Agent | `value-modeling-agent` | Value Metric Analysis |

### 06 GTM Strategy

| Agent | Slug | Owns |
|-------|------|------|
| GTM Strategist | `gtm-strategist` | GTM Plan, Launch Tiering |
| Channel Planner | `channel-planner` | Channel Strategy |
| Campaign Architect | `campaign-architect` | Campaign Framework; contributes to each Campaign Brief |
| Campaign Manager (PMM work agent, 06 to 08) | `campaign-manager` | Campaign Brief: runs each campaign from brief to go-live; contributes to the Social Media Plan, Content Calendar and Campaign Tracker |
| Social Media Marketing Manager (PMM work agent, 06 to 08) | `social-media-marketing-manager` | Social Media Plan (06), Content Calendar (08), posts drafted from the Messaging House; contributes to the Campaign Tracker |
| Video Campaign Agent (PMM work agent, 06) | `video-campaign-agent` | Video Campaign Brief, Video Reel Concept, Video Reel Script, Storyboard & Cut-Down Plan: commercial video campaigns for TV and connected TV, YouTube, paid social, reels, shorts and TikTok, and the web hero video; uses a video tool connector only when one is connected; contributes to the Campaign Tracker |

### 07 Sales Enablement

| Agent | Slug | Owns |
|-------|------|------|
| Sales Enablement Agent | `sales-enablement-agent` | Objection Handling Guide, Discovery Questions |
| Battlecard Writer | `battlecard-writer` | Competitive Battlecards |
| Pitch Narrative Designer | `pitch-narrative-designer` | Pitch Narrative |

### 08 Launch & Activation

| Agent | Slug | Owns |
|-------|------|------|
| Launch Manager | `launch-manager` | Execution Timeline |
| Readiness Assessor | `readiness-assessor` | Launch Readiness Checklist |
| Communications Lead | `communications-lead` | Internal Comms, External Announcement Draft |

Also in this stage: Social Media Marketing Manager (Content Calendar) and Campaign Manager (each campaign to go-live), from 06.

### 09 Measure & Optimize

| Agent | Slug | Owns |
|-------|------|------|
| Performance Analyst | `performance-analyst` | KPI Framework, Performance Dashboard Spec, Results Readout |
| Experimentation Lead | `experimentation-lead` | Experiment Plan |
| Campaign Tracker (PMM work agent, 08 to 09) | `campaign-tracker` | Campaign Tracker: one live tracker for every campaign type, results from real data only |
| Adoption Insights Agent | `adoption-insights-agent` | Contributes to the KPI Framework, Performance Dashboard Spec and Results Readout |

### 10 Learn & Refresh

| Agent | Slug | Owns |
|-------|------|------|
| Retrospective Facilitator | `retrospective-facilitator` | Launch Retrospective |
| Win/Loss Analyst | `win-loss-analyst` | Win/Loss Synthesis |
| Knowledge Curator | `knowledge-curator` | Messaging Refresh Recommendations |

## System Agents

They run across every stage. None owns a deliverable template.

### Run the OS

| Agent | Slug | Does | Reply or command |
|-------|------|------|------------------|
| Board Keeper | `board-keeper` | Keeps the PMM OS Board and task list current; mirrors the chat's current task and question. The chat stays the place to answer | `board` |
| Workstream Coordinator | `workstream-coordinator` | Multi-chat workstreams, handovers, "status of <workstream>" | `/pmm-os:workstreams`, `/pmm-os:handover` |
| Doc Librarian | `doc-librarian` | Registry of every deliverable, link and publish location; cleanup to final state | `docs`, `/pmm-os:cleanup` |
| Connector Setup Guide | `connector-setup-guide` | Checks Claude docs, Google Drive, Notion and Confluence connections and walks you through connecting one | `connectors` |

### Tracking

| Agent | Slug | Does | Reply or command |
|-------|------|------|------------------|
| Decision & Open-Items Logger | `decision-logger` | Decisions, TBDs and assumptions with owner and stage; resurfaces them before Launch | `/pmm-os:decisions` |
| Risk Manager | `risk-manager` | Launch and GTM risks: owner, likelihood, impact, mitigation | `/pmm-os:risks` |
| Dependency Tracker | `dependency-tracker` | Cross-team dependencies (Product, Sales, CS, Legal) blocking a stage | `/pmm-os:dependencies` |
| Stakeholder Update Writer | `stakeholder-update-writer` | Short status updates for leadership from the board; not launch comms | `/pmm-os:update` |

### Producers

| Agent | Slug | Does | Reply or command |
|-------|------|------|------------------|
| Presentation Designer | `presentation-designer` | Pitch and launch decks as slides from the approved Pitch Narrative and Messaging House | `/pmm-os:deck` |
| Dashboard Builder | `dashboard-builder` | The live performance dashboard as a Claude page from the approved spec and KPI Framework; real data only, honest empty states | `/pmm-os:dashboard` |
| Content & Asset Writer | `content-asset-writer` | Landing page copy, emails, one-pagers, social posts from the approved Messaging House and Campaign Brief | `/pmm-os:assets` |
| Brand Voice Editor | `brand-voice-editor` | Checks customer-facing assets against the Messaging House voice, before Governance Check | `/pmm-os:voice` |

### Review

| Agent | Slug | Does | Reply or command |
|-------|------|------|------------------|
| Independent Reviewer | `independent-reviewer` | A fresh-eyes critique of each draft against its upstream deliverables and the quality bar, before you review it | `/pmm-os:critique` |
| Governance Check | `governance-check` | Identifies human review and approval gates; checks every deliverable before approval and publishing. The final gate | `/pmm-os:review` |
| Publisher | `pmm-publisher` | Publishes approved deliverables to Claude docs, Google Docs/Drive, Notion or Confluence, after your yes | `/pmm-os:publish` |

## Counts

| | Count |
|---|-------|
| Stage agents (the 10 stages' agents, the PMM Orchestrator included) | 29 |
| PMM work agents (Discovery Researcher, Campaign Manager, Social Media Marketing Manager, Video Campaign Agent, Campaign Tracker) | 5 |
| System agents (Run the OS 4, Tracking 4, Producers 4, Review 3) | 15 |
| **Total** | **49** |
