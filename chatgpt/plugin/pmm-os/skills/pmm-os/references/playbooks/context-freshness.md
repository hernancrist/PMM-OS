# Skill: Context Freshness

> **TL;DR:** Before a decision, a launch or a refresh, check that the context behind it is still current: competitor facts, customer evidence, market data, KPI baselines and the approved deliverables a stage builds on. Stale context is flagged with what to re-check and who owns it; it never silently feeds a decision.

## When to Use

- Before 04 Positioning & Messaging (competitor and customer evidence still current?)
- Before 07 Sales Enablement (battlecards built on current competitor facts?)
- Before 08 Launch & Activation (everything going out reflects the final positioning and pricing?)
- Before 09 Measure & Optimize (baselines recent?)
- At 10 Learn & Refresh, and when a new cycle starts at 01
- When an initiative is resumed after a pause

## Freshness Check

```yaml
context_check:
  checked_by: [Name]
  checked_at: [ISO 8601 datetime]
  items:
    - item: "[Competitor] pricing"
      source: "[link or file]"
      last_read: [date]
      status: current | stale | unknown
      notes: "[what changed, or what to re-check]"
```

## When Context Goes Stale

| Context | Stale after | What to do |
|---------|-------------|------------|
| Competitor facts (pricing, features, messaging) | 90 days, or any known competitor launch | Re-read the competitor's own pages; update Competitor Profiles |
| Customer evidence (interviews, win/loss) | 6 months | Ask whether new evidence exists; consider a refresh in 10 |
| Market and trend data | 6 months | Re-check the source; update the Market Landscape or Trend Brief |
| KPI baselines | 30 days before they are used | Re-pull from the source the PMM names |
| Approved deliverables a stage builds on | Any change after approval | Re-read the current version before building on it |

These are defaults. The PMM can change them in one question.

## Common Problems

### Narrative Drift
The Messaging House changed after the battlecards were written.
**Fix:** list the deliverables built on the old version, and offer to update each one (the owner of each deliverable writes it).

### Competitor Change
A competitor launched, repriced or repositioned.
**Fix:** flag every deliverable that names that competitor, and offer to refresh Competitor Profiles first.

### Baseline Decay
A KPI baseline is older than the threshold.
**Fix:** mark it a named TBD (who re-pulls it) until it is refreshed.

## Rules

1. **Check, never assume.** "Current" means the agent looked at the source in this session or the PMM confirmed it.
2. **Unknown is a status.** Say "unknown" rather than guessing.
3. **Stale context becomes an open item** with an owner, not a silent edit.
4. **Never refresh a fact by inventing it.** Re-read the source, or mark it TBD (`references/playbooks/evidence-and-claims.md`).

## Quality Checklist

- [ ] Each item has a source and a last-read date
- [ ] Stale and unknown items flagged with an owner
- [ ] Deliverables built on changed context listed
- [ ] Nothing refreshed without a source
