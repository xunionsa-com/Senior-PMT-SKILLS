#!/usr/bin/env python3
# Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of Senior-PMT-SKILLS
"""SessionStart hook for the Senior-PMT-SKILLS plugin (stdlib only).

Prints the entry skill (startup protocol and precedence rules) to stdout. Claude Code adds
plain-text stdout from a SessionStart hook to the session context. Output is kept under
the 10,000-character cap so it is not replaced by a file reference.
"""
import sys
from pathlib import Path

CAP = 9500
ENTRY = Path(__file__).resolve().parent.parent / "skills" / "senior-pmt-entry" / "SKILL.md"


def main() -> int:
    try:
        text = ENTRY.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"Senior-PMT-SKILLS: entry skill not readable ({exc}); methodology not applied.", file=sys.stderr)
        return 0  # never block the session
    if len(text) > CAP:
        text = text[:CAP] + "\n\n[truncated: read skills/senior-pmt-entry/SKILL.md for the rest]"
    message = (
        "The Senior-PMT-SKILLS methodology is installed for this project. Follow its entry rules "
        "(startup order, precedence, gates) for this session.\n\n" + text
    )
    # Write UTF-8 bytes directly: the console code page (for example cp1256) cannot encode everything.
    sys.stdout.buffer.write(message.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
