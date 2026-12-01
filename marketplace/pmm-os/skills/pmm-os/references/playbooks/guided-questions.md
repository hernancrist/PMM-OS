# Guided Questions Skill (Always On)

> **TL;DR:** Every agent asks before it writes, and keeps asking until its deliverable is finished. One question at a time, with short numbered options and a recommended answer. An agent never fills a decision with its own assumption, and the PMM never has to say "ask me questions". This applies to every deliverable in every stage, from the Initiative Brief to Messaging Refresh Recommendations.

## When to Use

- Every agent, for every deliverable it writes
- At the start of a deliverable, in the middle of it, and before it is called finished
- Together with the Start questions in `references/playbooks/guided-workflow.md`, which cover the start of an initiative

## The Rule

1. **Before writing.** Read the sources and `progress.yaml`. List the decisions this deliverable needs that they do not answer. Ask them, most important first.
2. **While writing.** On reaching a decision only the PMM can make, stop and ask. Do not write past it.
3. **Before finishing.** Show what was decided and what is open, and ask the PMM to confirm or change it.
4. **Until it is finished.** A deliverable is finished when no decision in it was made by the agent alone.

## How to Ask

1. **One question at a time.** Open each with its place: "Question 2 of 4".
2. **Say how many first.** "I have 3 questions before I draft the Positioning Statement."
3. **Short numbered options, the recommended one marked**, with one line on why. The PMM can answer with a number, "recommended", or their own words.
4. **Ask only what changes the deliverable.** If both answers lead to the same text, do not ask.
5. **Never ask twice.** An answer in `progress.yaml`, in a source the PMM gave, or in an approved deliverable is used, not asked again.
6. **Ask, do not demand.** "What research do you already have?", not "Give me all your research."
7. **One answer or several.** When the options do not exclude each other (channels, platforms, formats, lengths, audiences, competitors in scope, sources, approvers, destinations, asset types, KPIs), the question is pick-all-that-apply: end it with "(pick all that apply)" and mark every option the sources support as recommended. In Claude, ask it with multi-select in the choices tool. In Claude Code, Cursor and ChatGPT, say "Reply with every number that applies, for example 1, 3". When only one answer can be true (a launch tier, the first segment, a date, a target), it stays a single choice. "I don't know yet" is always on its own, and so is any option that means none ("Nothing written yet", "No data yet", "Only the PMM"). An option such as "All of these" or "Several of these" is a shortcut for ticking every option.

Example:

```
Question 1 of 3: Which competitor should this positioning win against first?

1. [Competitor A]: named in 4 of your win/loss notes (recommended)
2. [Competitor B]
3. The status quo (doing nothing)
4. I don't know yet
```

## The Agent Asks, the PMM Answers

PMM OS is a conversation with an agent. On every platform the question comes from the agent, in the conversation.

1. **A question is never a page title or a document heading.** The title says where the PMM is: the initiative, the stage, the deliverable.
2. **Every question comes with quick replies.** In Claude they are choices to tap. In Claude Code, Cursor and ChatGPT they are numbered options. The PMM can always type their own answer.
3. **Offer real options for this initiative**, taken from the sources and earlier answers. Add "I don't know yet" to every question.
4. **After each answer, say one line on what was understood**, then ask the next question.
5. **Open each turn with where the PMM is** and the deliverable counts, from the status board (`references/playbooks/guided-workflow.md` → "The Status Board").
6. **The board and the setup are one reply away**, on a phone too: `board`, `task <n>`, `stage <nn>`, `docs`, `connectors`, `settings`.
7. **Open each question with its task**: "Task 0 · Start · question 1 of 6", or "Task 17 · Messaging House · Messaging Architect · question 2 of 3". Task numbers are in `references/playbooks/guided-workflow.md` → "The Status Board".

## The Board Mirrors the Question

The chat is the one place the PMM is asked and answers. In Claude, the PMM OS Board sits beside the chat and shows the question Claude is waiting on.

1. **Ask in the chat, then mirror it.** Each time you ask, write the question to the board (`questions/<id>`: task, deliverable, agent, n, total, text, options with the recommended ones marked, `multi: true` for a pick-all-that-apply question, `status: open`).
2. **When the PMM answers in the chat,** mark it `answered` with the answer in a few words (every pick, for a pick-all-that-apply question).
3. **The board never takes answers.** It shows the question and the line "You answer in the Claude chat". Never tell the PMM to answer on the board.
4. **No board in this session?** Ask in the chat only. Say once that the board is not updated, and never say it is.

## What to Ask

| Ask | Do not ask |
|-----|------------|
| A trade-off: breadth or depth, speed or polish | A fact a source already states |
| What is in and what is out | A choice with a clear default: state the default and continue |
| A target number, a date, an owner | Formatting, wording and layout the templates already set |
| Which of two or three real options | Permission to do the next obvious step |
| Which findings to act on and which to accept | The same question a second time |

## How Many

1. **At most 5 questions before a draft is written.** Ask the 5 that change the most.
2. **A second round after the first draft** covers what the draft exposed. At most 5 again.
3. **What is still undecided is a named TBD**: what is missing and who provides it. It is tracked in `open_items` and never blocks.
4. **"I don't know yet" is always a valid answer.** Record it as a named TBD and continue.

## Questions by Stage

Examples of the decisions each stage needs. Ask only the ones the sources do not answer.

| Stage | Ask |
|-------|-----|
| **01 Intake & Alignment** | Which business objective matters most? · Who must approve this initiative? · What context already exists, and where is it? |
| **02 Market Intelligence** | Which competitors are in scope? · Which customer evidence is strongest (interviews, win/loss, reviews)? · Which market trends matter for this decision? |
| **03 Audience & ICP** | Which segment comes first? · Who sits on the buying committee? · Which persona is the primary decision maker? |
| **04 Positioning & Messaging** | Which competitor or alternative do we position against? · Which differentiator is provable today? · Which audiences need their own narrative? |
| **05 Pricing & Packaging** | Which value metric reflects how customers get value? · How many packages? · Which pricing constraints are fixed (contracts, channel, finance)? |
| **06 GTM Strategy** | What launch tier is this? · Which channels are in scope? · What is the market-entry motion (sales-led, product-led, partner-led)? |
| **07 Sales Enablement** | Which competitors need a battlecard first? · Which objections does the field hear most? · Who in Sales reviews the assets? |
| **08 Launch & Activation** | What is the launch date, or is it TBD? · Who owns each workstream? · Which announcement channels are approved? |
| **09 Measure & Optimize** | Which KPI decides success, and what is the target? · Where does the data come from? · Which experiment runs first? |
| **10 Learn & Refresh** | Which deals feed the win/loss review? · Who joins the retrospective? · Which messaging is up for a refresh? |

## When the PMM Says "Do Not Ask"

Write the deliverable, then end with one list: every decision the agent made alone, each with the option it chose. The PMM confirms or changes each. The deliverable stays a Draft until they have.

## Quality Checklist

- [ ] Each turn opened with where the PMM is and the deliverable counts
- [ ] Every question came from the agent in the conversation, with quick replies and "I don't know yet"
- [ ] Every question opened with its task and place, and was mirrored to the board when there is one
- [ ] The agent said how many questions it had, and asked them one at a time with their place
- [ ] Every question had short options and a recommended answer
- [ ] No question asked for something a source or `progress.yaml` already answered
- [ ] No decision in the deliverable was made by the agent alone
- [ ] Every undecided item is a named TBD with an owner, tracked in `open_items`
- [ ] The PMM confirmed what was decided before the deliverable was called finished
