#!/usr/bin/env python3
# Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT,
# Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of Senior-PMT-SKILLS
"""install_methodology.py — install the Senior-PMT-SKILLS methodology into a project.

Stdlib-only. No network. Writes only inside the target directory. No package install (D34).

What it does:
  1. Copies the methodology sources (core/, phases/, adapters/, ENTRY.md, VERSION) and the
     goal renderer (bin/render_goal_prompt.py) into <target>/senior-pmt-skills/.
  2. Creates <target>/RULES_HINTS.md from adapters/RULES_HINTS.template.md, if absent (ADP-01).
  3. Creates AGENTS.md, CLAUDE.md, GEMINI.md pointer files, if absent. These are the only host
     conventions this repository verifies (D24). Nothing else is written.

What it never does:
  - Overwrite an existing RULES_HINTS.md or host pointer file.
  - Write outside the target directory.
  - Copy validators/ or the installer. validate.py checks the methodology repository itself,
    not a project. In a project, render your own goals with
    `python3 senior-pmt-skills/bin/render_goal_prompt.py --root . --check`
    (needs <project>/docs/goals/) and rely on the project's own tests and CI.

Usage:
  python3 bin/install_methodology.py --target <project-dir> [--dry-run] [--upgrade]

  --dry-run   print the plan, write nothing
  --upgrade   replace an existing <target>/senior-pmt-skills/ copy (never RULES_HINTS.md or host files)
"""
import argparse
import os
import shutil
import sys

SRC_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANAGED = "senior-pmt-skills"
TREE_DIRS = ["core", "phases", "adapters"]
TREE_FILES = ["ENTRY.md", "VERSION", os.path.join("bin", "render_goal_prompt.py")]
TEMPLATE = os.path.join("adapters", "RULES_HINTS.template.md")
HOST_FILES = {
    "AGENTS.md": "AGENTS.md-compatible hosts",
    "CLAUDE.md": "Claude Code",
    "GEMINI.md": "Gemini CLI",
}
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc")


def pointer_text(host_label):
    return (
        f"# Project instructions ({host_label})\n\n"
        f"This project follows the Senior-PMT-SKILLS methodology.\n\n"
        f"1. Read `{MANAGED}/ENTRY.md` and follow its startup protocol.\n"
        f"2. Read `RULES_HINTS.md` in this directory: it binds the rules to this project's stack (ADP-01).\n"
        f"3. Never claim completion without evidence. BLOCKED with evidence is a valid status (GEN-03).\n"
    )


def build_plan(target, upgrade):
    """Return a list of (action, path) without touching the filesystem."""
    plan = []
    managed = os.path.join(target, MANAGED)
    if os.path.exists(managed) and not upgrade:
        raise SystemExit(f"error: {managed} already exists. Rerun with --upgrade to replace the managed copy.")
    plan.append(("replace-tree" if os.path.exists(managed) else "copy-tree", managed))
    hints = os.path.join(target, "RULES_HINTS.md")
    plan.append(("skip-exists" if os.path.exists(hints) else "create", hints))
    for name in HOST_FILES:
        path = os.path.join(target, name)
        plan.append(("skip-exists" if os.path.exists(path) else "create", path))
    return plan


def apply_plan(target, plan):
    for action, path in plan:
        if action in ("copy-tree", "replace-tree"):
            if action == "replace-tree":
                shutil.rmtree(path)  # only the managed copy, by fixed name
            os.makedirs(path)
            for d in TREE_DIRS:
                shutil.copytree(os.path.join(SRC_ROOT, d), os.path.join(path, d), ignore=IGNORE)
            for f in TREE_FILES:
                os.makedirs(os.path.dirname(os.path.join(path, f)) or path, exist_ok=True)
                shutil.copy2(os.path.join(SRC_ROOT, f), os.path.join(path, f))
        elif action == "create" and os.path.basename(path) == "RULES_HINTS.md":
            shutil.copy2(os.path.join(SRC_ROOT, TEMPLATE), path)
        elif action == "create":
            host_label = HOST_FILES[os.path.basename(path)]
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(pointer_text(host_label))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Install the Senior-PMT-SKILLS methodology into a project.")
    ap.add_argument("--target", required=True, help="project directory (must exist)")
    ap.add_argument("--dry-run", action="store_true", help="print the plan and write nothing")
    ap.add_argument("--upgrade", action="store_true", help="replace an existing managed copy")
    args = ap.parse_args(argv)

    target = os.path.abspath(args.target)
    if not os.path.isdir(target):
        print(f"error: target directory does not exist: {target}", file=sys.stderr)
        return 1
    try:
        plan = build_plan(target, args.upgrade)
    except SystemExit as e:
        print(str(e), file=sys.stderr)
        return 1

    for action, path in plan:
        print(f"{action:13} {path}")
    if args.dry_run:
        print("dry run: nothing written")
        return 0
    apply_plan(target, plan)
    print("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
