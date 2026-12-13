#!/usr/bin/env python3
# Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT,
# Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of Senior-PMT-SKILLS
"""render_goal_prompt.py — render a goal's complete one-prompt execution package.

Implements the 4-layer implicit binding (core/AUTO_ACTIVATION.md, D18):
  1. Constitutional  — precedence + absolute prohibitions + cited gates verbatim from core/RULES.md
  2. Always-on delegates
  3. Context-derived delegates (trigger map parsed from core/AUTO_ACTIVATION.md)
  4. Explicit skills from the goal's own frontmatter

Stdlib-only. No network. No eval/exec of external input.

Usage:
  python3 bin/render_goal_prompt.py --goal TASK-P03-005-prompt-renderer
  python3 bin/render_goal_prompt.py --phase 03
  python3 bin/render_goal_prompt.py --check          # render every goal; exit 1 on any failure
  python3 bin/render_goal_prompt.py --list           # list all goal IDs
"""
import argparse
import os
import re
import sys

VERSION = "1.0.0"

# ---------------------------------------------------------------- repo paths
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOALS_DIR = os.path.join(ROOT, "docs", "goals")
RULES_MD = os.path.join(ROOT, "core", "RULES.md")
AUTO_MD = os.path.join(ROOT, "core", "AUTO_ACTIVATION.md")
HINTS_MD = os.path.join(ROOT, "RULES_HINTS.md")  # optional per-project adapter

RULE_ID_RE = re.compile(r"^([A-Z]{2,3})-(\d{2})$")  # families are 2 (UI) or 3 letters
GOAL_ID_RE = re.compile(r"^(GOAL-SYS|GOAL-P\d{2}|TASK-P\d{2}-\d{3})-[a-z0-9-]+$")
STATUS_VALUES = {
    "DRAFT", "CHARTERED", "PENDING", "READY", "IN_PROGRESS",
    "VERIFYING", "DONE", "BLOCKED", "BLOCKED-EXTERNAL", "FAILED", "RETIRED",
}

# ------------------------------------------------------- mini frontmatter
def parse_frontmatter(text):
    """Parse the restricted YAML subset used in goal files.

    Supports: scalar, [inline list], 'quoted'/\"quoted\" strings, true/false, null.
    Returns (dict, body) or raises ValueError.
    """
    m = re.search(r"\n?---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        raise ValueError("no frontmatter block found")
    data = {}
    for line in m.group(1).splitlines():
        line = line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"bad frontmatter line: {line!r}")
        key, _, raw = line.partition(":")
        key, raw = key.strip(), raw.strip()
        if raw.startswith("[") and raw.endswith("]"):
            inner = raw[1:-1].strip()
            data[key] = [x.strip().strip('"').strip("'") for x in inner.split(",")] if inner else []
        elif raw in ("true", "false"):
            data[key] = raw == "true"
        elif raw in ("null", "~", ""):
            data[key] = None
        else:
            data[key] = raw.strip('"').strip("'")
    return data, m.group(2).strip()


# ------------------------------------------------------------ rule catalog
def load_rules():
    """Parse core/RULES.md tables -> {rule_id: (severity, rule, verification)}."""
    rules = {}
    if not os.path.isfile(RULES_MD):
        return rules
    for line in open(RULES_MD, encoding="utf-8"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and RULE_ID_RE.match(cells[0]):
            rules[cells[0]] = (cells[1], cells[2], cells[3])
    return rules


def expand_gate_ids(raw_ids):
    """Expand gate entries: 'GEN-04' stays; 'DOD-01..06' expands to the range."""
    out = []
    for item in raw_ids:
        m = re.match(r"^([A-Z]{2,3})-(\d{2})\.\.(\d{2})$", item)
        if m:
            fam, a, b = m.group(1), int(m.group(2)), int(m.group(3))
            out.extend(f"{fam}-{i:02d}" for i in range(a, b + 1))
        else:
            out.append(item)
    return out


# ------------------------------------------------------------ trigger map
def load_trigger_map():
    """Parse the AUTO_ACTIVATION.md table -> [(trigger_text, [skills])]."""
    rows = []
    if not os.path.isfile(AUTO_MD):
        return rows
    for line in open(AUTO_MD, encoding="utf-8"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and not cells[0].startswith(("Trigger", "---")):
            skills = [s.strip() for s in re.split(r"\s*\+\s*|\s*·\s*", cells[1]) if s.strip()]
            rows.append((cells[0], skills))
    return rows


def context_skills(goal, trigger_map, index):
    """Resolve layer-3 delegates for a goal from the trigger map."""
    hit = []
    phase_num = (goal.get("phase") or "")[:2]
    status = goal.get("status")
    for trigger, skills in trigger_map:
        t = trigger.lower()
        fire = False
        if "session start" in t:
            fire = True  # every rendered prompt is a session context
        elif "phase transition" in t:
            fire = status in ("VERIFYING", "READY")
        elif ">1 ready" in t:
            ready = [g for g in index.values()
                     if g["fm"].get("status") == "READY" and g["fm"].get("id") != goal.get("id")]
            fire = len(ready) > 0
        elif "phase 01 entry" in t:
            fire = phase_num == "01"
        elif "phase 06 entry" in t:
            fire = phase_num == "06"
        elif "phase 07 entry" in t:
            fire = phase_num == "07"
        elif "phase 08 entry" in t:
            fire = phase_num == "08"
        elif "touches_pii" in t:
            fire = bool(goal.get("touches_pii"))
        elif "blocked" in t:
            fire = status in ("BLOCKED", "BLOCKED-EXTERNAL", "FAILED")
        elif "context-window" in t:
            fire = False  # runtime-only trigger; never fires at render time
        elif "skill added" in t:
            fire = False  # governance trigger; fires on skill diffs, not goal renders
        if fire:
            hit.extend(skills)
    return hit


# ------------------------------------------------------------ goal index
def load_goals():
    """Scan docs/goals -> {id: {"path": rel, "fm": dict, "body": str}}. Raises on duplicates."""
    index = {}
    for dirpath, _dirs, files in os.walk(GOALS_DIR):
        for f in sorted(files):
            if not f.endswith(".md") or not f.startswith(("GOAL-", "TASK-")):
                continue
            full = os.path.join(dirpath, f)
            text = open(full, encoding="utf-8").read()
            # skip the attribution header line before frontmatter
            fm_text = text[text.find("---\n"):]
            data, body = parse_frontmatter(fm_text)
            gid = data.get("id")
            if not gid:
                raise ValueError(f"{f}: missing id")
            if gid in index:
                raise ValueError(f"duplicate goal id {gid} ({f} and {index[gid]['path']})")
            index[gid] = {"path": os.path.relpath(full, ROOT), "fm": data, "body": body}
    return index


ALWAYS_ON = ["agent-health-context-manager", "documentation-knowledge-base",
             "stakeholder-communication-reporter"]

PROHIBITIONS = [
    "Never fake completion — BLOCKED with evidence is a valid status (GEN-03).",
    "No placeholder logic in production paths (GEN-02).",
    "Every success claim carries raw command output (GEN-04).",
    "No secrets in the repo (SEC-01).",
    "No alert / confirm / prompt dialog calls in product code (IMP-04).",
    "Never disable or weaken the implicit activation layers (D18).",
]

PRECEDENCE = "SEC > DOD > GEN-03 > IMP > DOC/AUD"


# ------------------------------------------------------------ rendering
def render(goal_id, index, rules, trigger_map):
    if goal_id not in index:
        raise KeyError(f"unknown goal id: {goal_id}")
    g = index[goal_id]
    fm, body = g["fm"], g["body"]

    gate_ids = expand_gate_ids(fm.get("gates") or [])
    unknown = [r for r in gate_ids if r not in rules]
    if unknown:
        raise ValueError(f"{goal_id}: unknown gate rule IDs: {', '.join(unknown)}")

    explicit = fm.get("skills") or []
    ctx = context_skills(fm, trigger_map, index)
    seen, ctx_u = set(), []
    for s in ctx:
        if s not in seen and s not in explicit:
            seen.add(s)
            ctx_u.append(s)

    L = []
    L.append(f"# Execution Package — {fm['id']}")
    L.append(f"name: {fm.get('name')} · level: {fm.get('level')} · phase: {fm.get('phase')} "
             f"· status: {fm.get('status')} · class: {fm.get('classification')}")
    L.append(f"parent: {fm.get('parent')} · branch: `{fm.get('branch')}` "
             f"· methodology_version: {fm.get('methodology_version')}")
    if fm.get("requires_human_act"):
        L.append("\n> **HUMAN ACT REQUIRED** (core/HUMAN_ACTS.md): this goal cannot complete "
                 "without explicit human confirmation. Prepare everything, show it, wait for the go.")

    L.append("\n## Layer 1 — Constitutional (always)")
    L.append(f"Precedence: **{PRECEDENCE}**. Absolute prohibitions:")
    L.extend(f"- {p}" for p in PROHIBITIONS)
    if os.path.isfile(HINTS_MD):
        L.append("- Project adapter `RULES_HINTS.md` is present — apply its stack bindings.")
    L.append("\nCited gates, verbatim from core/RULES.md:")
    for rid in gate_ids:
        sev, text, ver = rules[rid]
        L.append(f"- **{rid}** ({sev}): {text} — *verify:* {ver}")

    L.append("\n## Layer 2 — Always-on delegates")
    L.extend(f"- {s}" for s in ALWAYS_ON)

    L.append("\n## Layer 3 — Context-derived delegates (trigger map)")
    L.extend((f"- {s}" for s in ctx_u) if ctx_u else ["- (none fired for this goal's context)"])

    L.append("\n## Layer 4 — Explicit skills (goal frontmatter)")
    L.extend((f"- {s}" for s in explicit) if explicit else ["- (none)"])

    L.append("\n## Goal specification")
    L.append(body)

    L.append("\n## Execution protocol")
    L.append(f"1. Work on branch `{fm.get('branch')}` — one goal = one branch = one PR (D13).")
    L.append("2. On start: transition the goal to IN_PROGRESS (update frontmatter + REGISTRY.md).")
    L.append("3. On finish: run the cited gates, attach raw outputs, transition to VERIFYING.")
    L.append("4. DONE only after merge with gates green. On failure: max 2 retries with "
             "changes between attempts, then FAILED + escalation (PHASE_MODEL §8).")
    L.append("5. If blocked: set BLOCKED with the exact reason — never fake completion (GEN-03).")
    return "\n".join(L) + "\n"


# ------------------------------------------------------------ CLI
def main(argv=None):
    ap = argparse.ArgumentParser(description="Render a goal's one-prompt execution package.")
    ap.add_argument("--goal", help="goal ID, e.g. TASK-P03-005-prompt-renderer")
    ap.add_argument("--phase", help="phase number, e.g. 03 — render all its goals")
    ap.add_argument("--check", action="store_true", help="render every goal; exit 1 on any failure")
    ap.add_argument("--list", action="store_true", help="list all goal IDs")
    ap.add_argument("--root", help="project root holding docs/goals/ (default: this checkout); "
                    "rules and skills still come from this checkout")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    args = ap.parse_args(argv)

    if args.root:
        global ROOT, GOALS_DIR, HINTS_MD
        root = os.path.abspath(args.root)
        if not os.path.isdir(os.path.join(root, "docs", "goals")):
            print(f"ERROR: {root} has no docs/goals/ directory", file=sys.stderr)
            return 2
        ROOT, GOALS_DIR, HINTS_MD = root, os.path.join(root, "docs", "goals"), os.path.join(root, "RULES_HINTS.md")

    try:
        index = load_goals()
    except (ValueError, OSError) as e:
        print(f"ERROR loading goal graph: {e}", file=sys.stderr)
        return 1
    rules = load_rules()
    trigger_map = load_trigger_map()

    if args.list:
        for gid in sorted(index):
            print(gid)
        return 0

    if args.check:
        fails = 0
        for gid in sorted(index):
            try:
                render(gid, index, rules, trigger_map)
                print(f"PASS render {gid}")
            except Exception as e:  # report all, fail once
                fails += 1
                print(f"FAIL render {gid}: {e}")
        print(f"render check: {len(index) - fails}/{len(index)} OK")
        return 1 if fails else 0

    if args.phase:
        nn = args.phase.zfill(2)
        ids = [gid for gid in sorted(index)
               if re.match(rf"^(GOAL-P{nn}|TASK-P{nn})-", gid)]
        if not ids:
            print(f"ERROR: no goals found for phase {nn}", file=sys.stderr)
            return 1
        for gid in ids:
            print(render(gid, index, rules, trigger_map))
            print("\n" + "=" * 72 + "\n")
        return 0

    if args.goal:
        try:
            print(render(args.goal, index, rules, trigger_map))
        except (KeyError, ValueError) as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 1
        return 0

    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
