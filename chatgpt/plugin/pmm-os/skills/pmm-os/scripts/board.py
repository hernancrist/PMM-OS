#!/usr/bin/env python3
"""Write the PMM OS Board page with the initiative's state in it.

    python3 scripts/board.py board-state.json pmm-os-board.html

Run from the skill folder. A missing or empty state file gives the new, empty board (Task 0, Start).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAG = '<script type="application/json" id="board-state">{}</script>'


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 scripts/board.py board-state.json pmm-os-board.html")
    state = {}
    if os.path.exists(sys.argv[1]) and os.path.getsize(sys.argv[1]):
        with open(sys.argv[1], encoding="utf-8") as f:
            state = json.load(f)
    with open(os.path.join(HERE, "assets", "pmm-os-board.html"), encoding="utf-8") as f:
        page = f.read()
    if page.count(TAG) != 1:
        raise SystemExit("board.py: the board page has no empty board-state block")
    block = json.dumps(state, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(page.replace(TAG, TAG.replace("{}", block)))
    print("Wrote %s (%d deliverables, %d questions, %d to-dos)" % (
        sys.argv[2], len(state.get("deliverables") or {}), len(state.get("questions") or {}), len(state.get("todos") or {})))


if __name__ == "__main__":
    main()
