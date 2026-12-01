---
description: "Show and change the initiative's settings: publishing destination, approvers, stage path, workstreams."
---
# /pmm-os:settings

Show the initiative's settings, and change any of them with one question.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:settings
/pmm-os:settings --initiative <slug>
```

In a chat, reply `settings`, or "change where documents go".

## Output

```
settings · [Initiative]
1. Destination · Google Drive · [folder]
2. Approvers · [Name, role] · 2 more
3. Stage path · 01 → 10
4. Workstreams · none
5. Phone view · not set

Reply a number to change it.
```

| Setting | Saved as |
|---------|----------|
| Publishing destination and location | `publishing` |
| Approvers, and which stages each approves | `approvers` |
| Stage path | `path` |
| Workstreams and owners | `workstreams` |
| Phone view | for this session |

## Rules

1. Each change is one question with quick replies, and the answer is saved.
2. Values the PMM has not given show "not set".
3. Approval before publishing is not a setting. It is always on.

## Agent

Uses `references/agents/pmm-orchestrator.md`
