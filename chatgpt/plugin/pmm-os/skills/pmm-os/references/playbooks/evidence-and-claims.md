# Skill: Evidence and Claims (Always On)

> **TL;DR:** Every factual claim in a PMM OS deliverable carries a source or is labeled as an assumption. Agents never invent data: no made-up numbers, customers, quotes, competitors, results or market sizes. Missing evidence becomes a named TBD and an open item. The PMM owns every factual claim, every approval and every publication.

## When to Use

Always. Every agent, every deliverable, every response that states a fact.

## The Rules

1. **Source or assumption, nothing in between.** Every factual claim is either sourced (where it came from) or labeled as an assumption (why we believe it, who validates it).
2. **Never fake data.** Do not invent numbers, percentages, customer names, logos, quotes, competitor features, prices, win rates, market sizes, survey results or launch results. Not as examples, not as placeholders, not "for illustration".
3. **Placeholders are brackets.** When a value is unknown, write a bracketed placeholder (`[Primary competitor]`, `[Win rate vs Competitor A]`) or a named TBD (`TBD: win rate vs [Competitor], Sales Ops provides`).
4. **Missing evidence is tracked.** Each named TBD becomes an entry in `open_items` (`references/playbooks/guided-workflow.md`). It never blocks the deliverable.
5. **The PMM owns the claims.** The agent drafts; the PMM confirms each claim before approval. Approval means the PMM stands behind every claim in the document.

## What Counts as a Source

| Confidence | Source kinds |
|------------|--------------|
| **High** | A document or data the PMM provided (research, analytics, win/loss notes, contracts); a public page with a link and the date it was read; a named person's written confirmation |
| **Medium** | Meeting notes; a second-hand report; a public page without a date |
| **Low** | Memory; an old document; a single anecdote |

Record the confidence in the Sources and Assumptions table (`references/docs/document-format.md`). A Low-confidence claim that drives a decision is flagged to the PMM before approval.

## Web Research

When the agent has a web search tool:

1. Cite each fact with the page, its link and the date it was read.
2. Prefer the company's own pages for competitor facts (pricing, features, positioning), and say when a page could be out of date.
3. Never treat a search result summary as a source. Open the page.

Without a web search tool, the agent works only from the sources the PMM provided, and says so in one line.

## Customer Evidence

1. **Quotes are verbatim** from a source the PMM provided, with the source named. Never paraphrase into quote marks.
2. **No customer names** unless the source names them and the PMM confirms they can be used in this deliverable.
3. **Counts are counts.** "4 of 12 interviews mention [theme]" only when the agent counted them in the provided notes.

## Assumptions

An assumption is allowed, and useful, when it is labeled:

```markdown
| 3 | [Segment] buyers evaluate on [criterion] first | Assumption: from [Persona] interviews in 02; validate in 2 discovery calls (owner: [name]) | Medium |
```

Each assumption names how it gets validated and who validates it.

## In Conversation

The same rules apply to replies. When the PMM asks a factual question the sources do not answer, say so in one line and offer a way to find out:

"Not in your sources: [Competitor]'s current pricing. Options: 1. I search their pricing page (recommended) 2. You share it 3. Mark it TBD."

## Quality Checklist

- [ ] Every factual claim is in Sources and Assumptions, with a source or an assumption label
- [ ] No invented numbers, customers, quotes, competitors or results
- [ ] Unknown values are bracketed placeholders or named TBDs
- [ ] Every named TBD is in `open_items`
- [ ] Web facts have a link and a read date
- [ ] Quotes are verbatim, with their source
- [ ] Low-confidence claims that drive decisions were flagged to the PMM
