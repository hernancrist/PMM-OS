# Session Handover Skill

> **TL;DR:** Before a session ends, write down where the initiative stands so the next session starts without asking what happened: the objective, what is done, what is verified, what is left, open decisions, open items, and one next action. With a PMM OS Board, the handover lives on the board. Without one, it is one `HANDOVER.md`.

**Attribution:** Adapted from [phuryn/product-engineering](https://github.com/phuryn/product-engineering) handover skill (MIT License, Copyright 2026 Pawel Huryn), by way of Product OS. See NOTICE.md.

## When to Use

- The session is ending, or the chat has run long
- Work continues tomorrow or in a new chat
- A workstream passes to another chat or person (`references/playbooks/multi-chat.md`)
- The PMM is waiting on an approval or on information from someone else

## With a PMM OS Board

In Claude, an initiative has a board, and the handover lives on it.

1. **Write the handover to the board** as `handover/<workstream id>` (or `handover/lead` for a single chat), with the fields in `references/playbooks/multi-chat.md`. Do not make a file.
2. **The next chat starts from the board link and one prompt**, which the board shows with a Copy button.
3. **A file is the fallback only**, when the next chat cannot read the board.

The rest of this skill applies where there is no board: Claude Code, Cursor and ChatGPT.

## Core Principle

A long session forgets details: answers scroll away, context gets summarized, and what remains sounds right but has lost the specifics. **Write the state down where it cannot be summarized.**

## Steps

### 1. Check Against Reality First

Before writing, check what this session believes against what exists:

| Check | How |
|-------|-----|
| **Deliverables** | Each file or doc named in `progress.yaml` exists, with the status it claims |
| **Approvals** | Each `approved` deliverable has `approved_by` and `approved_on` |
| **Published pages** | Each `published` deliverable has a link that opens |
| **Open items** | `open_items` matches the TBDs inside the deliverables |

A report from earlier in the session is a claim. Check it before copying it.

### 2. Write What the Next Session Needs

| Section | Contains |
|---------|----------|
| **Objective** | What the initiative is for, in one line, and who owns it |
| **Where it stands** | Current stage, deliverables in progress, in review, approved, published |
| **Verified** | What was checked and how. Anything unchecked says "not checked" |
| **Left to do** | In order, each small enough to start on |
| **Open decisions** | Each with options, a recommendation, and whose decision |
| **Open items** | Each entry from `open_items`: what is missing, owner, revisit by |
| **Where things are** | Files, docs, board, published links |
| **Next action** | One concrete first step. Never "continue" |

Keep it short enough to stay true.

### 3. Put It in One Place

1. The PMM OS Board, when the initiative has one.
2. Otherwise one `HANDOVER.md` at the initiative folder (`initiatives/<slug>/HANDOVER.md`), rewritten in place each time.

**Nothing secret goes in it:** no passwords, tokens or private customer data. Only where such things are kept.

### 4. Tell the PMM How to Start the Next Session

End with the one line to give the next session:

> Read `initiatives/<slug>/HANDOVER.md` and start from its next action.

## Handover Template

```markdown
# [Initiative name] — Handover

**Date:** [YYYY-MM-DD]
**Workstream:** [name, or "lead"]

## Objective
[What the initiative is for, in one line, and who owns it]

## Where It Stands
| Stage | Status | Deliverables |
|-------|--------|--------------|
| [NN Stage] | [Not started / In progress / Complete / Complete with open items / Skipped] | [n of m approved] |

## Verified
| What | Result | Checked |
|------|--------|---------|
| [check] | [outcome] | Yes / Not checked |

## Left to Do
1. [Next deliverable or step]
2. [Following step]

## Open Decisions
| Decision | Options | Recommendation | Whose decision |
|----------|---------|----------------|----------------|
| [decision] | [A, B] | [recommendation] | [PMM / approver] |

## Open Items
| Id | Missing | Owner | Revisit by |
|----|---------|-------|------------|
| [OI-n] | [what] | [who or TBD] | [stage] |

## Where Things Are
| Thing | Location |
|-------|----------|
| Progress | initiatives/[slug]/progress.yaml |
| Deliverables | initiatives/[slug]/[stage-folder]/ |
| Published | [links] |

## Next Action
[One concrete step]
```

## How It Relates to progress.yaml

| File | Purpose |
|------|---------|
| `progress.yaml` | Stages, deliverable status, open items, workstreams |
| `HANDOVER.md` | What the next session needs to start, with what was verified |

The handover points to `progress.yaml`; it does not redefine it.

## Quality Checklist

- [ ] Checked against the real deliverables before writing
- [ ] Unchecked items marked "not checked"
- [ ] Next action is concrete, not "continue"
- [ ] Open items listed with owner and revisit stage
- [ ] Open decisions have a recommendation and an owner
- [ ] Nothing secret included
- [ ] Resume line provided
