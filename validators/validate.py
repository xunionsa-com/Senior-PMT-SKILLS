#!/usr/bin/env python3
# Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT,
# Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of Senior-PMT-SKILLS
"""validate.py — 16 mechanical repo checks + self-test. Green or it didn't happen.

Stdlib-only. No network. Exit 0 when all checks pass, 1 otherwise.

Usage:
  python3 validators/validate.py [--root PATH]   # run the 16 checks
  python3 validators/validate.py --self-test     # seed violations into a temp copy; all must be caught
"""
import os, re, shutil, subprocess, sys, tempfile

VERSION = "1.0.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RULE_ID_RE = re.compile(r"^([A-Z]{3})-(\d{2})$")
GATE_RANGE_RE = re.compile(r"^([A-Z]{3})-(\d{2})\.\.(\d{2})$")
GOAL_ID_RE = re.compile(r"^(GOAL-SYS|GOAL-P\d{2}|TASK-P\d{2}-\d{3})-[a-z0-9-]+$")
STATUS_VALUES = {"DRAFT", "CHARTERED", "PENDING", "READY", "IN_PROGRESS",
                 "VERIFYING", "DONE", "BLOCKED", "BLOCKED-EXTERNAL", "FAILED", "RETIRED"}
CLASS_VALUES = {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
HEADER_MARK = "**Senior-PMT-SKILLS**"  # matches EN + AR attribution headers
AUTHOR_LINE = re.compile(r"^(> Author: Eng\. Salah Alssayani.*|> المؤلف:.*|# Author: Eng\. Salah Alssayani.*)")
# forbidden dialog literals, built by concatenation so this file does not trip its own scan
FORBIDDEN = [w + "(" for w in ("alert", "confirm", "prompt")]

REQUIRED_FILES = [
    "ENTRY.md", "README.md", "README.ar.md", "LICENSE", "AUTHORS", "NOTICE", "CHANGELOG.md",
    "VERSION", "SECURITY.md", "CODEOWNERS", "AGENTS.md", "CLAUDE.md", "GEMINI.md",
    "RULES_HINTS.md", "session_track.md",
    "core/RULES.md", "core/PHASE_MODEL.md", "core/META_RULES.md", "core/AUTO_ACTIVATION.md",
    "core/HUMAN_ACTS.md", "core/OWNERSHIP.md", "core/COMPLIANCE_MATRIX.md",
    "core/templates/TEMPLATE_goal_system.md", "core/templates/TEMPLATE_goal_phase.md",
    "core/templates/TEMPLATE_goal_task.md",
    "docs/goals/REGISTRY.md", "docs/goals/METRICS.md",
    "docs/design-decisions/README.md",
    "bin/render_goal_prompt.py", "adapters/RULES_HINTS.template.md", "adapters/hosts/README.md",
]

# owner markers allowed only in: the standard header line, or these whitelisted files
MARKER_WHITELIST = {"LICENSE", "AUTHORS", "NOTICE", "CHANGELOG.md",
                    os.path.join("docs", "design-decisions", "README.md")}
OWNER_MARKERS = ["Eng. Salah Alssayani", "salahAlssayani", "salahalssayani", "Taizz University", "صلاح"]


def rel_files(root, exts=None, skip_dirs=(".git",)):
    out = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for f in sorted(files):
            if exts and not f.endswith(exts):
                continue
            out.append(os.path.relpath(os.path.join(dirpath, f), root))
    return sorted(out)


def parse_frontmatter(text):
    m = re.search(r"\n?---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        raise ValueError("no frontmatter block")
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


def load_rules(root):
    rules = {}
    with open(os.path.join(root, "core", "RULES.md"), encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and RULE_ID_RE.match(cells[0]):
                rules[cells[0]] = cells[1]
    return rules


def load_goals(root):
    goals = {}
    gdir = os.path.join(root, "docs", "goals")
    for dirpath, _d, files in os.walk(gdir):
        for f in sorted(files):
            if not (f.endswith(".md") and f.startswith(("GOAL-", "TASK-"))):
                continue
            full = os.path.join(dirpath, f)
            text = open(full, encoding="utf-8").read()
            fm_text = text[text.find("---\n"):]
            data, body = parse_frontmatter(fm_text)
            data["__path"] = os.path.relpath(full, root)
            data["__body"] = body
            goals[data.get("id", f)] = data
    return goals


def expand_gates(raw):
    out = []
    for item in raw:
        m = GATE_RANGE_RE.match(item)
        if m:
            fam, a, b = m.group(1), int(m.group(2)), int(m.group(3))
            out.extend(f"{fam}-{i:02d}" for i in range(a, b + 1))
        else:
            out.append(item)
    return out


class Ctx:
    def __init__(self, root):
        self.root = root
        self._rules = None
        self._goals = None
    @property
    def rules(self):
        if self._rules is None:
            self._rules = load_rules(self.root)
        return self._rules
    @property
    def goals(self):
        if self._goals is None:
            self._goals = load_goals(self.root)
        return self._goals


# ------------------------------------------------------------------ checks
def c01_required_files(ctx):
    missing = [f for f in REQUIRED_FILES if not os.path.isfile(os.path.join(ctx.root, f))]
    return (not missing, f"missing required files: {missing}" if missing else
            f"{len(REQUIRED_FILES)} required files present")

def c02_attribution_headers(ctx):
    bad = []
    for rel in rel_files(ctx.root, exts=(".md",)):
        if rel.startswith(".github"):
            continue
        if HEADER_MARK not in open(os.path.join(ctx.root, rel), encoding="utf-8").read():
            bad.append(rel)
    return (not bad, f"files missing attribution header: {bad[:5]}" if bad else
            "all .md files carry the attribution header")

def c03_rules_catalog(ctx):
    rules = ctx.rules
    if len(rules) < 50:
        return False, f"rules catalog too small ({len(rules)}) — parse failure?"
    fams = {}
    for rid in rules:
        fam = rid.split("-")[0]
        fams.setdefault(fam, []).append(int(rid.split("-")[1]))
    gaps = [f for f, nums in fams.items() if sorted(nums) != list(range(1, len(nums) + 1))]
    return (not gaps, f"families with numbering gaps: {gaps}" if gaps else
            f"{len(rules)} rules across {len(fams)} families, sequential")

def c04_goal_identity(ctx):
    problems = []
    for gid, g in ctx.goals.items():
        if not GOAL_ID_RE.match(gid):
            problems.append(f"{gid}: bad ID grammar")
        if g.get("status") not in STATUS_VALUES:
            problems.append(f"{gid}: bad status {g.get('status')!r}")
        if not g["__path"].endswith(f"{gid}.md"):
            problems.append(f"{gid}: filename mismatch ({g['__path']})")
    return (not problems, "; ".join(problems[:5]) if problems else
            f"{len(ctx.goals)} goals: IDs, statuses, filenames valid")

def c05_graph_integrity(ctx):
    goals = ctx.goals
    sys_goals = [g for g in goals.values() if g.get("level") == "system"]
    problems = []
    if len(sys_goals) != 1:
        problems.append(f"expected exactly 1 system goal, found {len(sys_goals)}")
    sys_id = sys_goals[0]["id"] if sys_goals else None
    for gid, g in goals.items():
        lvl, parent = g.get("level"), g.get("parent")
        if lvl == "system":
            if parent is not None:
                problems.append(f"{gid}: system goal must have parent null")
        elif lvl == "phase":
            if parent != sys_id:
                problems.append(f"{gid}: phase goal parent != system goal")
        elif lvl == "task":
            if parent not in goals or goals.get(parent, {}).get("level") != "phase":
                problems.append(f"{gid}: task parent {parent!r} is not a phase goal")
        else:
            problems.append(f"{gid}: unknown level {lvl!r}")
    return (not problems, "; ".join(problems[:5]) if problems else
            "3-level graph intact: 1 system, all parents resolve")

def c06_dependencies(ctx):
    goals = ctx.goals
    problems = []
    for gid, g in goals.items():
        for dep in g.get("depends_on") or []:
            if dep not in goals:
                problems.append(f"{gid}: dangling depends_on {dep}")
    # cycle detection
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {g: WHITE for g in goals}
    def visit(n, stack):
        color[n] = GRAY
        for dep in goals[n].get("depends_on") or []:
            if dep not in goals:
                continue
            if color[dep] == GRAY:
                stack.append(n)
                return True
            if color[dep] == WHITE and visit(dep, stack):
                stack.append(n)
                return True
        color[n] = BLACK
        return False
    stack = []
    if any(color[g] == WHITE and visit(g, stack) for g in goals):
        problems.append(f"dependency cycle involving {stack[-1]}")
    return (not problems, "; ".join(problems[:5]) if problems else
            "all depends_on resolve; graph acyclic")

def c07_dor_lint(ctx):
    problems = []
    for gid, g in ctx.goals.items():
        if g.get("classification") not in CLASS_VALUES:
            problems.append(f"{gid}: bad classification")
        if not g.get("estimate"):
            problems.append(f"{gid}: missing estimate")
        body = g["__body"]
        scope_m = re.search(r"## Scope(.*?)(?:\n## )", body, re.S)
        if not scope_m or "In scope:" not in scope_m.group(1) or "Out of scope:" not in scope_m.group(1):
            problems.append(f"{gid}: scope in/out missing")
        acc_m = re.search(r"## Acceptance(.*?)(?:\n## |\Z)", body, re.S)
        if not acc_m or not re.search(r"\d", acc_m.group(1)):
            problems.append(f"{gid}: acceptance not metric-bearing (no numeric criterion)")
    return (not problems, "; ".join(problems[:5]) if problems else
            "DoR lint: classification, estimate, scope, falsifiable acceptance — all present")

def c08_gate_citations(ctx):
    rules = ctx.rules
    problems = []
    for gid, g in goals_dummy(ctx) if False else ctx.goals.items():
        for rid in expand_gates(g.get("gates") or []):
            if not RULE_ID_RE.match(rid):
                problems.append(f"{gid}: malformed gate {rid!r}")
            elif rid not in rules:
                problems.append(f"{gid}: unknown gate {rid}")
    return (not problems, "; ".join(problems[:5]) if problems else
            "all cited gates exist in core/RULES.md")
