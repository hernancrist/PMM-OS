# Platform Compatibility

> **TL;DR:** PMM OS works the same way in Claude, Claude Code, Cursor and ChatGPT: the same stages, questions, deliverables and approval rules. What changes is how you ask (plain language or commands), where documents live, and where progress is saved. Pick the platform you already use.

## At a Glance

| | Claude (web, desktop, mobile) | Claude Code | Cursor | ChatGPT |
|---|------------------------------|-------------|--------|---------|
| **Best for** | Most PMMs; works on a phone | PMMs comfortable in a terminal | PMMs already using Cursor | Teams on ChatGPT |
| **How you ask** | Plain language; tap choices | `/pmm-os:<command>` or plain language | Plain language, by role | Plain language |
| **Agents** | One agent at a time | All 48, as subagents | All 48, from `.cursor/agents/` | One role at a time |
| **Deliverables** | Claude docs and pages | Markdown files in `initiatives/` | Markdown files in `initiatives/` | Files in the chat or canvas |
| **Progress** | The live PMM OS Board page | `progress.yaml` | `progress.yaml` | A handover you paste into the next chat |
| **Publishing** | Claude docs (default), Google, Notion, Confluence | Through connected tools; otherwise files | Files to upload or paste | Through connected apps; otherwise text to paste |
| **Setup** | [claude-ai/README.md](../../claude-ai/README.md) | [installation.md](../setup/installation.md#claude-code) | [installation.md](../setup/installation.md#cursor) | [chatgpt/README.md](../../chatgpt/README.md) |

## What Stays the Same Everywhere

1. Start: six questions, then a playback you accept
2. The 10 stages, 48 agents and 46 deliverables
3. Guided questions before every deliverable, one at a time, with a recommended answer
4. Every claim sourced or labeled an assumption; no invented data
5. Governance Check before approval; nothing published without your yes
6. The board and the short replies: `board`, `task <n>`, `docs`, `next`, `later`, `approve`, `connectors`, `settings`

## Claude

Claude leads the conversation and keeps the PMM OS Board up to date as a live page. Deliverables are Claude docs; the Messaging House and Competitive Battlecards can also be pages. Workstreams run in separate chats, each starting from the board link and one prompt. Setup: [claude-ai/README.md](../../claude-ai/README.md).

## Claude Code

The `pmm-os` plugin adds the `/pmm-os:*` commands, and the 48 agents run as subagents with their own context. Deliverables are Markdown files in `initiatives/<initiative>/<stage-folder>/`. Progress is in `progress.yaml`. Command list: [commands.md](../reference/commands.md).

## Cursor

The project rule in `.cursor/rules/pmm-os.mdc` loads PMM OS on every chat. Ask by role: "Read `.claude/agents/positioning-strategist.md` and draft the Positioning Statement." Agents are also in `.cursor/agents/`.

## ChatGPT

A ChatGPT Project (or a custom GPT) with the instructions in `chatgpt/project-instructions.md` and the file pack in `chatgpt/pack/`. One role at a time. At the end of a session, ask for the handover and paste it into the next chat.

## Where the Content Lives

All content is written once in `.claude/` (agents, skills, commands), `templates/` and `docs/`. The Claude Code plugin (`marketplace/pmm-os/`) and the ChatGPT pack (`chatgpt/pack/`) are built from it.

## Switching Platforms

1. Ask for the handover on the platform you are leaving (`/pmm-os:handover`, or "hand this over")
2. Bring the handover and your approved deliverables to the new platform
3. Say "Start PMM OS" and share the handover; the Orchestrator continues from its next action
