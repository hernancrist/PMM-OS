# Multi-Workstream

> **TL;DR:** An initiative can run in several chats, or with several people, at the same time. Each one owns a named workstream, such as "Intelligence" or "Enablement". The PMM OS Board holds everyone's progress and handover. Every chat reads the board first and writes only its own part. Ask "status of <workstream>" in any chat.

## When It Helps

| Situation | Example |
|-----------|---------|
| Stages that can run at the same time | 02 Market Intelligence + 03 Audience & ICP after 01; 07 Sales Enablement + 08 Launch & Activation preparation after 06 |
| Several people on the team | One PMM owns positioning, another owns enablement |
| A chat has run long | Start a fresh chat for the next stage, from the board |

## How It Works

1. **The Orchestrator offers once** when parallel stages start: "Yes, two workstreams" or "No, one at a time"
2. **You name each workstream** in plain words: "Intelligence", "Audience", "Positioning", "Enablement", "Launch"
3. **Each workstream owns its stages.** One stage belongs to one workstream at a time
4. **The first chat leads.** It owns Start, Stage 01, open items, Governance Check and publishing
5. **The handover is on the board.** A new chat starts from the board link and one prompt

## Starting a Second Chat

The Orchestrator gives you the steps and one prompt:

1. Open a new chat in the same Claude project
2. Paste the prompt as the first message, and send it
3. To check on it, open the board, or ask "status of <name>" in any chat

The prompt looks like this:

```
Continue the PMM OS workstream "Enablement" (enablement) from this board: <board link>
Read the board first. Do the next step in the handover, and only that step. Then write your workstream and its handover back to the board, and report.
```

The board shows the same prompt with a Copy button.

## When a Person Owns a Workstream

A teammate can own a workstream instead of a chat ("Enablement: [Name]"). The handover is written for them: the goal, the deliverables, the inputs, the rules, and how to report back. Tell the lead chat when their status changes.

## Rules Every Chat Follows

1. Read the board first, write your own part last
2. Write only your own workstream and the deliverables of your stages
3. To change something another workstream owns, say what should change and let its owner write it
4. Never report the board as updated unless the write succeeded

## In Claude Code and Cursor

Agents already run with their own context, so a second chat is rarely needed. Workstreams are kept in `progress.yaml`, and handovers in `initiatives/<initiative>/HANDOVER.md`.

Reference: `.claude/skills/multi-chat.md`, `.claude/skills/session-handover.md`.
