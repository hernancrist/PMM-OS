# Multi-Workstream Skill

> **TL;DR:** An initiative can run in several chats, or with several people, without losing its place. Each chat or person owns one named workstream (for example "Intelligence", "Positioning", "Enablement", "Launch"). The handover lives on the PMM OS Board. Every chat reads the board first and writes only its own part. "Status of <workstream>" works in any chat. The PMM never manages files or context.

## When to Use

1. Stages that can run in parallel are about to start (below)
2. More than one person on the team works on the initiative
3. A chat has run long, or its work changes kind
4. A message opens with "Continue the PMM OS workstream"
5. The PMM asks for the status of a workstream

## Stages That Run in Parallel

| When | In parallel | Suggested workstreams |
|------|-------------|-----------------------|
| After 01 Intake & Alignment is done | 02 Market Intelligence + 03 Audience & ICP | "Intelligence", "Audience" |
| After 06 GTM Strategy is done | 07 Sales Enablement + 08 Launch & Activation preparation | "Enablement", "Launch" |

All other stages run in order: each reads the approved deliverables of the stages that inform it. When a parallel pair starts, the PMM Orchestrator asks once whether to split it into workstreams, with choices to tap: "Yes, two workstreams", "No, one at a time".

## Workstreams

A workstream is one line of work in an initiative, owned by one chat or one person.

1. **The PMM names each one** in plain words. Ask once, with two or three suggestions to tap ("Intelligence", "Positioning", "Enablement", "Launch").
2. **Use those names in every reply.** Never "the other chat" or "chat 2".
3. **Its id** is the name in lower case with hyphens: `enablement`.
4. **Each workstream owns its stages.** A stage belongs to one workstream at a time.
5. **One workstream leads.** It is the chat that started the initiative. It owns Start, Stage 01, the board's summary, publishing and Governance Check.
6. **An initiative with one chat has no workstream rows.** Add them when the second one starts.

## When to Propose a Second Chat

Propose a second chat, with one question to tap, when any of these is true:

1. A parallel pair of stages starts (above).
2. The chat has been summarized once already.
3. The work is a different kind from the rest of the chat.

Never propose it for a single small deliverable. If the PMM says no, carry on and do not ask again for that stage.

After a yes, write the workstream and its handover to the board. Then reply with only these steps and the prompt:

1. Open a new chat in the same project.
2. Paste this prompt as the first message, and send it.
3. To see how it is going, open the board, or ask here for "status of <name>".

The PMM starts the new chat. Say so.

## The Handover Lives on the Board

The handover is a board entry, `handover/<workstream id>`. It is not a file.

| Field | What it holds |
|-------|---------------|
| `goal` | What this workstream is for, in one or two sentences |
| `stages` | The stages it owns, and the deliverables in each |
| `inputs` | Links to the approved deliverables and sources it reads |
| `rules` | What the output must follow (brand, approvers, sources) |
| `steps` | The deliverables left, in order, each with `done` true or false |
| `decisions` | Decisions the PMM already made that this workstream must respect |
| `report` | How and when to report back |

Rules:

1. **Write it before the second chat starts**, in full. The second chat has nothing else.
2. **Keep it current.** After each deliverable, mark the step done.
3. **Starting a workstream takes one prompt**, the same every time:

```
Continue the PMM OS workstream "<name>" (<id>) from this board: <board link>
Read the board first. Do the next step in the handover, and only that step. Then write your workstream and its handover back to the board, and report.
```

4. **Show that prompt once in a reply**, in one block, never reworded.
5. **A file is the fallback only.** When the new chat cannot read the board, the board offers "Download the handover" as one file.

### Starting From the Prompt

When a message opens with "Continue the PMM OS workstream":

1. Open the board from its link and read the summary, `workstreams/<id>` and `handover/<id>`.
2. Say in two lines what you read: the workstream, the step you will do, and the counts.
3. Ask no Start questions. The initiative exists.
4. Do the next step in the handover, asking the guided questions that deliverable needs.
5. Write `workstreams/<id>` and `handover/<id>`, then report.

If you cannot read the board, say so in one line and ask for the handover file.

## Ownership

1. **Each chat writes only its own `workstreams/<id>` and `handover/<id>`**, and the deliverables of the stages it owns.
2. **The lead chat owns everything else:** the summary, Start, Stage 01, open items, publishing.
3. **Two chats never write the same deliverable.** To change something you do not own, say what should change and let its owner write it.
4. **Read the board first, write your part last**, in every chat.
5. **Never say the board is updated when the write did not succeed.**

A workstream's open items go to the lead's `open_items` list: the workstream reports them; the lead records them.

## Board Row

`workstreams/<id>` holds one row of the board's Workstreams card.

| Field | What it holds |
|-------|---------------|
| `name`, `owner`, `by` | The PMM's name for it; who runs it; `claude` or `person` |
| `stages`, `step`, `steps` | The stages it owns, and step n of m |
| `status`, `next` | `planned`, `working`, `review`, `paused`, `blocked` or `done`; one sentence on what is next |
| `updated` | The time of the last write |

## Status Across Chats

When the PMM writes "status of <workstream>" in any chat:

1. Read that workstream's board entry.
2. Where you have the tool, check the real output: the documents exist, their status, their links.
3. Answer in this shape, and no longer:

```
Enablement finished 2 of 4: Competitive Battlecards and Pitch Narrative are in review.

Board line: changed 25 minutes ago
Next: Objection Handling Guide, question 1 of 4.

What I checked
1. The board entry for Enablement
2. The two documents: both exist, status In review
```

Say plainly what you cannot do: you cannot watch another chat live.

## When a Person Owns a Workstream

1. **The workstream is "<Name>: <person>"**, with `by` set to `person`.
2. **Its handover is written for a person:** the goal, the deliverables, the inputs, the rules, and how to report back.
3. **The board shows the same row.** The PMM updates it by telling the lead chat.

## In Claude Code and Cursor

Agents run as subagents with their own context, and state lives in files.

1. **Delegate as before.** An agent that runs as a subagent is not a workstream and needs no question.
2. **Without a board**, keep the same fields under `workstreams` in `progress.yaml`, and the handover in `HANDOVER.md` (`references/playbooks/session-handover.md`).

## Less to Read

1. **One file or none. One prompt**, shown once per reply.
2. **Steps are numbered, and no more than five.**
3. **When the PMM says they are overwhelmed**, reply with only: what to use, the steps, the prompt, and what to ignore.

## Quality Checklist

- [ ] Each workstream has the PMM's name for it and one owner
- [ ] Each stage belongs to one workstream at a time
- [ ] The handover is on the board, and its steps match the last deliverable done
- [ ] Each chat wrote only its own part
- [ ] Every board write was confirmed before it was reported
- [ ] The prompt was shown once, unchanged
