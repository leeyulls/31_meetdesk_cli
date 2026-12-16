#!/usr/bin/env python3
"""MeetDesk CLI - Zero-dependency offline meeting notes parser (MIT)."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ACTION_RE = re.compile(r"^(?:[-*]\s*)?(?:\[\s*\]|\[ACTION\]|ACTION:|TODO:)\s*(.+)$", re.IGNORECASE)
DECISION_RE = re.compile(r"^(?:[-*]\s*)?(?:\[DECISION\]|DECISION:)\s*(.+)$", re.IGNORECASE)
OWNER_RE = re.compile(r"@([A-Za-z0-9_\-가-힣]+)")


def decode_file(path: Path) -> str:
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "cp949", "euc-kr"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def parse_notes(text: str) -> dict:
    notes, actions, decisions = [], [], []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if m := ACTION_RE.match(s):
            body = m.group(1).strip()
            owner = (OWNER_RE.search(body) or [None, "Unassigned"])[1]
            actions.append({"task": OWNER_RE.sub("", body).strip(" -|:"), "owner": owner})
        elif m := DECISION_RE.match(s):
            body = m.group(1).strip()
            owner = (OWNER_RE.search(body) or [None, "Team"])[1]
            decisions.append({"decision": OWNER_RE.sub("", body).strip(" -|:"), "owner": owner})
        else:
            notes.append(s.lstrip("-* ").strip())
    return {"notes": notes, "decisions": decisions, "actions": actions}


def to_markdown(data: dict) -> str:
    lines = ["## Notes", *(f"- {n}" for n in data["notes"]), "", "## Decisions"]
    lines.extend(f"- {d['decision']} ({d['owner']})" for d in data["decisions"])
    lines.extend(["", "## Action Items"])
    lines.extend(f"- [ ] {a['task']} (@{a['owner']})" for a in data["actions"])
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Parse raw meeting notes into Decisions & Action Items.")
    ap.add_argument("input_file", type=Path, help="Path to raw meeting notes (.txt/.md)")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    args = ap.parse_args()
    if not args.input_file.is_file():
        print(f"Error: file not found: {args.input_file}", file=sys.stderr)
        return 1
    parsed = parse_notes(decode_file(args.input_file))
    print(json.dumps(parsed, ensure_ascii=False, indent=2) if args.format == "json" else to_markdown(parsed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
