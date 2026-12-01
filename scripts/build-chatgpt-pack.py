#!/usr/bin/env python3
"""Build the ChatGPT pack: PMM OS source files bundled into 10 Markdown files.

Each bundled file starts on a line `FILE: <path>`. A relative Markdown link between two
source files cannot work inside the pack, so it becomes the link text followed by the
file's path in backticks, the same path its `FILE:` line shows. Never edit chatgpt/pack/ by hand.

Usage:
    python3 scripts/build-chatgpt-pack.py           # write chatgpt/pack/
    python3 scripts/build-chatgpt-pack.py --check   # exit 1 if chatgpt/pack/ is out of date
"""
import glob
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "chatgpt", "pack")

STAGE_AGENTS = {
    "01": ["pmm-orchestrator", "stakeholder-alignment-lead", "product-context-analyst"],
    "02": ["market-research-analyst", "competitive-intelligence-analyst", "discovery-researcher", "customer-insights-agent"],
    "03": ["icp-strategist", "persona-researcher", "buyer-journey-designer"],
    "04": ["positioning-strategist", "messaging-architect"],
    "05": ["pricing-strategist", "packaging-analyst", "value-modeling-agent"],
    "06": ["gtm-strategist", "channel-planner", "campaign-architect", "campaign-manager", "social-media-marketing-manager", "video-campaign-agent"],
    "07": ["sales-enablement-agent", "battlecard-writer", "pitch-narrative-designer"],
    "08": ["launch-manager", "readiness-assessor", "communications-lead"],
    "09": ["performance-analyst", "experimentation-lead", "adoption-insights-agent", "campaign-tracker"],
    "10": ["retrospective-facilitator", "win-loss-analyst", "knowledge-curator"],
}


def agents(stages, skip=()):
    out = []
    for s in stages:
        out.append(sorted(glob.glob(os.path.join(ROOT, ".claude", "skills", f"stage-{s}-*.md")))[0])
        out += [os.path.join(ROOT, ".claude", "agents", a + ".md") for a in STAGE_AGENTS[s] if a not in skip]
    return out


def templates(stages):
    out = []
    for s in stages:
        out += sorted(glob.glob(os.path.join(ROOT, "templates", f"{s}-*", "*.md")))
    return out


def p(*rel):
    return [os.path.join(ROOT, r) for r in rel]


PACK = [
    ("01-how-to-work.md", "Clear Output style, guided questions, evidence and claims, current state only",
     p(".claude/skills/clear-output.md", ".claude/skills/guided-questions.md", ".claude/skills/evidence-and-claims.md",
       ".claude/skills/doc-hygiene.md", ".claude/skills/context-freshness.md")),
    ("02-guided-workflow.md", "Start, the 10 stages, progress, the board, workstreams, handover, the PMM Orchestrator and the run-the-OS and tracking agents",
     p(".claude/skills/guided-workflow.md", ".claude/agents/pmm-orchestrator.md", ".claude/skills/multi-chat.md",
       ".claude/skills/session-handover.md", ".claude/agents/board-keeper.md", ".claude/agents/workstream-coordinator.md",
       ".claude/agents/doc-librarian.md", ".claude/agents/connector-setup-guide.md", ".claude/agents/decision-logger.md",
       ".claude/agents/risk-manager.md", ".claude/agents/dependency-tracker.md", ".claude/agents/stakeholder-update-writer.md")),
    ("03-governance-publishing.md", "Review, Governance Check, publishing, the Publisher, the producer agents, the document format",
     p(".claude/skills/governance-review.md", ".claude/agents/independent-reviewer.md", ".claude/agents/governance-check.md",
       ".claude/skills/publishing.md", ".claude/agents/pmm-publisher.md", ".claude/agents/presentation-designer.md",
       ".claude/agents/dashboard-builder.md", ".claude/agents/content-asset-writer.md", ".claude/agents/brand-voice-editor.md",
       "docs/reference/document-format.md")),
    ("04-intelligence-agents.md", "Stage 01-03 agents", agents(["01", "02", "03"], skip=("pmm-orchestrator",))),
    ("05-strategy-agents.md", "Stage 04-06 agents", agents(["04", "05", "06"])),
    ("06-activation-agents.md", "Stage 07-08 agents", agents(["07", "08"])),
    ("07-optimization-agents.md", "Stage 09-10 agents", agents(["09", "10"])),
    ("08-templates-intelligence.md", "Stage 01-03 templates", templates(["01", "02", "03"])),
    ("09-templates-strategy.md", "Stage 04-06 templates", templates(["04", "05", "06"])),
    ("10-templates-activation-optimization.md", "Stage 07-10 templates", templates(["07", "08", "09", "10"])),
]


LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+)\)")


def unlink(text, rel):
    """Turn relative links into `text (`path`)`; keep URLs, anchors and placeholders such as (link)."""
    def sub(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:|^#|^/", target) or ("." not in target and "/" not in target):
            return m.group(0)
        path = posixpath.normpath(posixpath.join(posixpath.dirname(rel), target.split("#")[0]))
        if not os.path.exists(os.path.join(ROOT, path)):
            raise SystemExit(f"build-chatgpt-pack: {rel} links to {target}, which does not exist")
        return f"{label} (`{path}`)"
    return LINK.sub(sub, text)


def render(title, files):
    parts = [f"# PMM OS pack: {title}\n"]
    for f in files:
        rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
        parts.append(f"\nFILE: {rel}\n\n" + unlink(open(f, encoding="utf-8").read().rstrip(), rel) + "\n")
    return "".join(parts)


def main():
    check = "--check" in sys.argv
    stale = []
    if not check:
        os.makedirs(OUT, exist_ok=True)
        for old in glob.glob(os.path.join(OUT, "*.md")):
            os.remove(old)
    for name, title, files in PACK:
        text = render(title, files)
        path = os.path.join(OUT, name)
        if check:
            if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
                stale.append(name)
        else:
            open(path, "w", encoding="utf-8").write(text)
    if check:
        print("pack up to date" if not stale else "pack out of date: " + ", ".join(stale))
        sys.exit(1 if stale else 0)
    print(f"wrote {len(PACK)} files to chatgpt/pack/")


if __name__ == "__main__":
    main()
