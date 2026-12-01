# The PMM OS Board

> **TL;DR:** The board is one page that shows a PMM OS initiative at a glance, beside your Claude chat. Claude asks every question in the chat and keeps the board in step: the question it is waiting on with its numbered options, your task list, the task in hand, the 10 stages, every deliverable, the agents, open items, what is published and what is connected. You answer in the chat, and you tick your to-dos on the board. A new board shows Task 0, Start, question 1 with its options, and every stage and deliverable not started. Nothing on it is made up, and there is no sample data.

![The PMM OS Board on a new initiative: Start question 1 with its options, the task list, Working on now, the 10-stage bar, four numbers and the Tasks view](../docs/images/pmm-os-board.png)

Light theme: `docs/images/pmm-os-board-light.png`. Phone: `docs/images/pmm-os-board-phone.png`.

## What It Shows

From the top, in the same order as the Product OS board:

1. **The header**: "Live · updated by Claude <time>" (or "From your files" when opened as a file), the Guide button, "Open in new tab" (once Claude has saved the board's link), and the Auto, Light and Dark switch.
2. **Claude is waiting for you, in your chat**: the question Claude asked and is waiting on, with its place ("Task 0 · Start · PMM Orchestrator", "Question 1 of 6" and a dot per question), the question in large type, its numbered options with the recommended one marked, and "I don't know yet · becomes an open item". Under it: "Answer in your Claude chat", the five steps every task runs (Your answers → Draft → Your review → Governance Check → Approved) and "Then:" the next task. The options are shown, not tapped: you answer in the chat.
3. **Your tasks · Task list** (beside the question on a wide screen, under it on a phone): Task 0 Start, then every numbered task on your path with its agent, stage and status. The task in hand is highlighted. Tap a task to see its questions and answers.
4. **Working on now**: the task in hand, with chips for its task number, what it is made as, "Made by the <agent>", its stage and contributors, and "! n TBD". "What it is" and "What it is for" (Claude's own lines, or the template's line and the deliverables it feeds). On the right: "Step n of 5" with the steps strip, what Claude is doing, and "Then: …".
5. **The initiative**: its name, one line on what is happening, "n of 10 stages done", your path, and the 10-stage bar. Select a stage on the bar to open it.
6. **To-dos for people** with a checkbox, owner and priority, and **Workstreams** with each handover and the "Copy the prompt" button, when there are any.
7. **Four numbers**, each with a coloured top edge: deliverables approved (of all deliverables in the catalog), in progress, open items (each with an owner), stages complete (of 10).
8. **How the initiative is doing, written by Claude**: up to six notes, each marked Going well, Gap or Risk.
9. **Six views, one at a time**:
   1. **Tasks** (first): "S Start · 6 of 6 questions answered · Done", then one row per stage ("01 Intake & Alignment · 1 of 4 deliverables · Complete", with its task numbers or "not on your path"). Each row opens into its tasks: each deliverable with its task number, status, "! n TBD", agent, the line on what it decided and its link. Start opens into its answers and the questions still to come.
   2. **Stages**: Start and the 10 stages. Start shows its six steps and the three starting scenarios with their walkthroughs and recommended paths. Each stage shows its objective, agents, deliverables, output and the stages it informs.
   3. **Deliverables N**: a table of every deliverable: Deliverable (with its one-line note), Made as, Stage, Status (with "! n TBD"), Open (the link) and Published (a badge per destination). Filters: All, In progress, Done, Not started, Deferred.
   4. **Open items**: every TBD, assumption, risk and decision still needed, with owner and stage.
   5. **Published and connected**: published links by destination, your connectors, and your saved settings.
   6. **Agents N**: every agent with what it does and what to say to call it, grouped by stage, then the system agents by group (Run the OS, Tracking, Producers, Review).
10. **A badge for every state**, with a sign and a word, so it never depends on colour. The Guide explains each one.

It follows your device's light or dark setting, or your choice. It fits Claude's artifact panel beside the chat and a phone. The counts of agents and deliverables come from the catalog, never from a number written into the page.

## How You Get It

1. Add PMM OS to Claude (see the main README, "Start Here").
2. Say *"Start PMM OS"*.
3. When the initiative has a name, Claude makes the board as your own artifact and gives you the link.

The board is private to you until you share it. Share it with the people who follow the initiative. They see it update, and they cannot change it.

## How Claude Writes to It

The page never runs the initiative. It only shows what Claude writes. Claude writes in one of two places, with the same fields in both.

| Where the board is open | Where Claude writes |
|-------------------------|---------------------|
| In Claude, as an artifact | The page's own database. The page redraws live. |
| As a file (Claude Code, Cursor) | The `board-state` block inside the file. Claude rewrites that block from `initiatives/<initiative-slug>/progress.yaml`, and the page shows "From your files". |

The page has three fixed blocks near the end:

1. `catalog`: the 10 stages; every deliverable (one per template, with its owner, contributors, its "what" line and the deliverables it informs); the six Start steps with their options; the starting scenarios; every agent (described in the words of its agent file, with what to say, and a group for the system agents); and the four publish destinations. `python3 scripts/board_catalog.py` rewrites it from the agents, templates and skills on disk, and `python3 scripts/check_board.py` checks it matches. Claude never edits it for an initiative.
2. `board-state`: `{}` on a new board. Used only when the board is opened as a file.
3. `capabilities`: what the page needs in Claude: a database, who is viewing, and file saving (for the handover download).

If there is no data, the board shows Task 0, Start, question 1 of 6 with its options (from the catalog) as the question in hand, and every stage and deliverable as not started.

### The chat asks, the board mirrors

1. **Claude asks every question in the chat**, with choices to tap in Claude and numbered options elsewhere, exactly as in Product OS.
2. **Claude mirrors the task in hand and its question to the board**: it writes the question, with the same options it offered in the chat, to `questions/<id>` when it asks it, and marks it answered with the PMM's answer when the PMM replies in the chat. The board shows the newest open question and its options in its "Claude is waiting for you, in your chat" card.
3. **The board never takes answers.** The one thing a reader changes on it is the tick on a to-do.
4. **Before Claude has written anything**, the board shows Start question 1 from the catalog.

### The data

In Claude, each row is a database document. In the `board-state` block, the same rows are grouped under the names on the left (`initiative`, `links`, `deliverables`, `questions`, `open_items`, `workstreams`, `handover`, `todos`), each keyed by its id.

| Document | Fields |
|----------|--------|
| `initiative/state` | `name`, `where` (one line: stage, deliverable, what is happening), `next` (what Claude is waiting for, in plain words), `stage` (the current stage, 1 to 10), `current` (the id of the deliverable in hand), `scenario` (`A`, `B`, `C` or `own`), `path` (the stages on the PMM's path, such as `[2, 4, 7]`, written when the PMM accepts the playback), `tasks` (optional: the deliverable slugs on the accepted plan, in task order; task 1 is the first), `active_roles` (the agent slugs working now), `start` (`{"done": 2, "total": 6, "answers": [{"q": "short label", "a": "the answer in a few words"}]}`), `stages` (only to force a stage's state, with a stage status: `{"5": "skipped"}`, or `not_started`, `in_progress`, `complete`, `complete_with_open_items`), `insights` (up to 6 of `{"kind": "ok" or "gap" or "risk", "text"}`: Going well, Gap, Risk), `connectors` (each `{"name", "status": "Connected" or "Not connected" or "Not used", "detail"}`), `settings` (each `{"label", "value"}`), `board` (the board's own `https://claude.ai/...` link), `lead` (the workstream id of the lead chat), `updated` (ISO 8601 time) |
| `initiative/links` | `board` (the board's link, when it is kept apart from the state) |
| `deliverables/<template-slug>` | `status` (`not_started`, `in_progress`, `in_review`, `approved`, `published`, `skipped`, `deferred`: the same values as `progress.yaml`), `step` (the sub-step, 1 to 4: 1 your answers or 2 draft while `in_progress`; 3 your review or 4 Governance Check while `in_review`; for `deferred`, where it stopped), `kind` (what it is made as: `doc` Claude doc, `page` Claude artifact, `file` Markdown file, `gdoc` Google Doc, `notion` Notion page, `confluence` Confluence page), `agent` (the agent's name, shown as "Made by the <agent>"; the catalog owner is shown when it is left out), `url` (https link once it exists), `published` (each `{"where": "Notion", "url"}`, a destination badge), `what` and `for` (one sentence each; without them the board shows the template's line and the deliverables it feeds), `doing` and `left` (one line each, in Working on now), `note` (one line on what it decided, under its name), `tbd` (the number of named TBDs in it, the "! n TBD" badge; without it the board counts its open items of kind `tbd`) |
| `questions/<id>` | One per question asked in the chat: `task` (the task number; 0 is Start), `deliverable` (template slug, or `start`), `agent` (the agent's slug or name), `n` and `total` ("Question 2 of 4"), `text`, `options` (each `{"label", "recommended": true}`, the same options offered in the chat; the board shows them numbered with the recommended one marked), `idk` (`false` to leave out "I don't know yet", as at the playback), `status` (`open` while Claude waits for the answer, `answered` after), `answer` (the PMM's answer in a few words), `order` (newer is higher), `asked` (ISO 8601 time). The board shows the newest open one in the "Claude is waiting for you" card, and counts the answered ones on each task in the Tasks view |
| `open_items/<id>` | `text`, `owner`, `stage` (1 to 10), `deliverable` (template slug), `kind` (`tbd`, `assumption`, `risk`, `decision`), `status` (`open`, `resolved`, `accepted`), `note`, `order` |
| `workstreams/<id>` | The fields in `.claude/skills/multi-chat.md` (Board Row): `name` (the PMM's name for it), `owner`, `by` (`claude` or `person`), `stages` (the stages it owns, as numbers or stage folders such as `"04-positioning-messaging"`), `step` and `steps`, `status` (`planned`, `working`, `review`, `paused`, `blocked`, `done`), `next`, `updated`. Optional for the board: `counts` (up to 6 of `{"label", "value"}`), `url`, `round_minutes`, `order` |
| `handover/<id>` | Same id as its workstream, with the fields in `.claude/skills/multi-chat.md` (The Handover Lives on the Board): `goal`, `stages` (the stages it owns and the deliverables in each: one line or a list), `inputs` (each `{"label", "url"}` or a line of text), `rules` (a list), `steps` (each `{"text", "done"}`), `decisions` (a list), `report`. Optional for the board: `links`, `ids`, `counts`, `updated` |
| `todos/<id>` | `text`, `detail`, `owner`, `priority` (Highest, High, Medium, Low, Lowest), `key` and `url` (an optional link), `done` (Claude writes `false`; the board writes `true` and `doneAt` when someone ticks it), `order` |

Rules the page follows:

1. **Only the catalog's deliverables.** A `deliverables` id must be a template slug from the catalog, such as `messaging-house`. Any other id is ignored, so the board never shows a deliverable PMM OS does not have.
2. **Links must be `https://`.** Anything else is not shown as a link.
3. **A stage's state comes from its deliverables**: `complete` when every one is approved, published or skipped; `complete_with_open_items` when the rest are deferred or the stage still has open items; `skipped` when every one is skipped; `in_progress` when one has started or it is the current stage; otherwise `not_started`. `stages` overrides this.
4. **Task numbers.** Task 0 is Start. Tasks 1 and up are `tasks` in order; without it, the deliverables of each stage on `path`, in path order and catalog order. A stage that appears twice on a path (Scenario C: 07 → 03 → 04 → 07) keeps its deliverables at its last visit. Before the playback, the board shows the scenario's recommended path, marked as recommended.
5. **Older status words still read.** A board written with earlier words is shown in the current ones: `planned` as Not started, `asking` and `writing` as In progress, `review` and `governance` as In review, `paused` as In progress, `blocked` as Deferred, `done` as Approved (or Complete for a stage).
6. **The tick on a to-do is the only write the page makes**, and only in Claude. Opened as a file, the checkboxes are off and the page says to tell Claude in the chat.

## What It Does and Does Not Do

| It does | It does not |
|---------|-------------|
| Show every stage, deliverable, open item, workstream and connector, with links | Run the initiative. Claude does that in your chat. |
| Update by itself while Claude works | Take answers or approvals. You answer and approve in the chat; the board mirrors the question. |
| Show an honest empty state: Start question 1 and everything not started | Show sample or made-up initiative data. There is no sample-data preview (Product OS has none either) |
| Work on a phone, in light and dark | Publish anything. The Publisher does that, after your yes. |

Visual style from Hernán Cristaldi's PMM OS concept.
