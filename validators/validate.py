#!/usr/bin/env python3
# Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT,
# Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of Senior-PMT-SKILLS
"""validate.py — 19 mechanical repo checks + self-test. Green or it didn't happen.

Stdlib-only. No network. Exit 0 when all checks pass, 1 otherwise.

Usage:
  python3 validators/validate.py [--root PATH]   # run the 19 checks (PATH must exist)
  python3 validators/validate.py --self-test     # seed violations into a temp copy; all must be caught
"""
import argparse, ast, os, re, shutil, subprocess, sys, tempfile

VERSION = "1.0.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RULE_ID_RE = re.compile(r"^([A-Z]{2,3})-(\d{2})$")  # families are 2 (UI) or 3 letters
GATE_RANGE_RE = re.compile(r"^([A-Z]{2,3})-(\d{2})\.\.(\d{2})$")
GOAL_ID_RE = re.compile(r"^(GOAL-SYS|GOAL-P\d{2}|TASK-P\d{2}-\d{3})-[a-z0-9-]+$")
STATUS_VALUES = {"DRAFT", "CHARTERED", "PENDING", "READY", "IN_PROGRESS",
                 "VERIFYING", "DONE", "BLOCKED", "BLOCKED-EXTERNAL", "FAILED", "RETIRED"}
CLASS_VALUES = {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
HEADER_MARK = "**Senior-PMT-SKILLS**"  # matches EN + AR attribution headers
AUTHOR_LINE = re.compile(r"^(> Author: Eng\. Salah[ -]Alssayani.*|> المؤلف:.*|# Author: Eng\. Salah[ -]Alssayani.*)")  # accepts canonical hyphenated form (1ab6613) and legacy spaced form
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
    for gid, g in ctx.goals.items():
        for rid in expand_gates(g.get("gates") or []):
            if not RULE_ID_RE.match(rid):
                problems.append(f"{gid}: malformed gate {rid!r}")
            elif rid not in rules:
                problems.append(f"{gid}: unknown gate {rid}")
    return (not problems, "; ".join(problems[:5]) if problems else
            "all cited gates exist in core/RULES.md")

def c09_skill_inventory(ctx):
    skills = {}
    for base in ("core/skills", "phases"):
        bpath = os.path.join(ctx.root, base)
        if not os.path.isdir(bpath):
            continue
        for dirpath, _d, files in os.walk(bpath):
            if "SKILL.md" in files:
                name = os.path.basename(dirpath)
                fm, _b = parse_frontmatter(open(os.path.join(dirpath, "SKILL.md"), encoding="utf-8").read())
                skills[name] = fm.get("name")
    problems = [f"{d}: frontmatter name {fm!r} != dir" for d, fm in skills.items() if fm != d]
    referenced = set()
    for g in ctx.goals.values():
        referenced.update(g.get("skills") or [])
    missing = referenced - set(skills)
    if missing:
        problems.append(f"goals reference unknown skills: {sorted(missing)}")
    if len(skills) != 32:
        problems.append(f"expected 32 skill dirs, found {len(skills)}")
    return (not problems, "; ".join(problems[:5]) if problems else
            "32 skills, frontmatter names match dirs, goal references resolve")

def c10_generalization_lint(ctx):
    leaks = []
    for rel in rel_files(ctx.root, exts=(".md", ".py", ".js", ".yml")):
        if rel in MARKER_WHITELIST or rel.startswith("docs" + os.sep + "sessions"):
            continue
        path = os.path.join(ctx.root, rel)
        for i, line in enumerate(open(path, encoding="utf-8"), 1):
            if AUTHOR_LINE.match(line.strip()):
                continue
            if rel.startswith("validators") or rel.startswith("bin"):
                if "Salah" in line and ("OWNER_MARKERS" in line or "Author:" in line):
                    continue
            for marker in OWNER_MARKERS:
                if marker in line:
                    leaks.append(f"{rel}:{i} ({marker})")
    return (not leaks, f"owner-marker leaks: {leaks[:5]}" if leaks else
            "no owner markers outside LICENSE/AUTHORS/NOTICE/CHANGELOG/decision-log/headers")

def c11_link_integrity(ctx):
    broken = []
    link_re = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
    for rel in rel_files(ctx.root, exts=(".md",)):
        if rel.startswith(".github"):
            continue
        path = os.path.join(ctx.root, rel)
        for m in link_re.finditer(open(path, encoding="utf-8").read()):
            target = m.group(1)
            if re.match(r"^[a-z]+:", target) or target.startswith("<"):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), target))):
                broken.append(f"{rel} -> {target}")
    return (not broken, f"broken relative links: {broken[:5]}" if broken else
            "0 broken relative links")

def c12_branch_naming(ctx):
    problems = []
    for gid, g in ctx.goals.items():
        br = g.get("branch") or ""
        if not re.match(r"^(feat|fix|chore|docs)/[a-z0-9-]+$", br):
            problems.append(f"{gid}: bad branch {br!r}")
        elif gid.lower().replace("_", "-") not in br:
            problems.append(f"{gid}: branch {br!r} does not contain the goal id")
    return (not problems, "; ".join(problems[:5]) if problems else
            "all goal branches follow feat/<id>-<slug>")

def c13_forbidden_literals(ctx):
    hits = []
    for rel in rel_files(ctx.root, exts=(".py", ".js")):
        for i, line in enumerate(open(os.path.join(ctx.root, rel), encoding="utf-8"), 1):
            for lit in FORBIDDEN:
                if re.search(r"(?<![A-Za-z_])" + re.escape(lit), line):
                    if "FORBIDDEN" in line or "re.escape" in line or "built by concatenation" in line:
                        continue
                    hits.append(f"{rel}:{i} {lit}")
    return (not hits, f"forbidden dialog literals: {hits[:5]}" if hits else
            "no alert/confirm/prompt calls in executable files")

def c14_activation_binding(ctx):
    problems = []
    for gid, g in ctx.goals.items():
        if g.get("status") in ("DONE", "VERIFYING"):
            ev_m = re.search(r"## Evidence(.*?)(?:\n## |\Z)", g["__body"], re.S)
            ev = ev_m.group(1).strip() if ev_m else ""
            if not ev or not re.search(r"[A-Z]{3}-\d{2}|docs/|\.py|\.md", ev):
                problems.append(f"{gid}: {g['status']} without gate-citing evidence")
    return (not problems, "; ".join(problems[:5]) if problems else
            "all DONE/VERIFYING goals carry gate-citing evidence (AUTO_ACTIVATION binding)")

def c15_registry_version_sync(ctx):
    reg = open(os.path.join(ctx.root, "docs", "goals", "REGISTRY.md"), encoding="utf-8").read()
    missing = [gid for gid in ctx.goals if gid not in reg]
    version = open(os.path.join(ctx.root, "VERSION"), encoding="utf-8").read().strip()
    changelog = open(os.path.join(ctx.root, "CHANGELOG.md"), encoding="utf-8").read()
    ver_ok = re.search(rf"^##\s+{re.escape(version)}\b", changelog, re.M) is not None
    problems = []
    if missing:
        problems.append(f"REGISTRY missing goals: {missing[:3]}")
    if not ver_ok:
        problems.append(f"VERSION {version} has no CHANGELOG entry")
    return (not problems, "; ".join(problems) if problems else
            f"REGISTRY lists all {len(ctx.goals)} goals; VERSION {version} matches CHANGELOG")

def c16_renderer_check(ctx):
    proc = subprocess.run([sys.executable, os.path.join(ctx.root, "bin", "render_goal_prompt.py"),
                           "--check"], capture_output=True, text=True)
    last = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else proc.stderr.strip()
    return (proc.returncode == 0, f"renderer --check: {last}")


def c17_trigger_map(ctx):
    """Every skill named in core/AUTO_ACTIVATION.md's trigger map must exist (D37)."""
    path = os.path.join(ctx.root, "core", "AUTO_ACTIVATION.md")
    if not os.path.isfile(path):
        return (False, "core/AUTO_ACTIVATION.md missing")
    skills = set()
    for base in ("core/skills", "phases"):
        bpath = os.path.join(ctx.root, base)
        if not os.path.isdir(bpath):
            continue
        for dirpath, _d, files in os.walk(bpath):
            if "SKILL.md" in files:
                skills.add(os.path.basename(dirpath))
    named, rows = set(), 0
    for line in open(path, encoding="utf-8").read().splitlines():
        if not line.startswith("|") or line.startswith("| Trigger") or set(line) <= set("|- "):
            continue
        cells = line.split("|")
        if len(cells) < 4:
            continue
        rows += 1
        for tok in re.split(r"\+|,", cells[2]):
            name = re.sub(r"\(.*?\)", "", tok).strip().strip("`")
            if name:
                named.add(name)
    if rows == 0:
        return (False, "no trigger-map rows parsed from core/AUTO_ACTIVATION.md")
    unknown = sorted(named - skills)
    if unknown:
        return (False, f"trigger map names unknown skills: {unknown}")
    return (True, f"{rows} trigger rows; all {len(named)} named skills exist")


# Secret patterns: high-confidence token shapes only, so the scan stays quiet on prose.
SECRET_PATTERNS = [
    ("aws access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("github token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{60,})")),
    ("private key block", re.compile(r"-----BEGIN (?:(?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY|PGP PRIVATE KEY BLOCK)-----")),
    ("slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("openai/anthropic key", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{32,}")),
    ("assigned secret", re.compile(r"(?i)\b(?:api[_-]?key|secret|password|passwd|token)\s*[:=]\s*['\"][A-Za-z0-9/+_=-]{16,}['\"]")),
]
SELF_REL = os.path.join("validators", "validate.py")
SECRET_SCAN_SKIP_EXT = (".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf", ".zip")

def c18_secret_scan(ctx):
    hits = []
    for rel in rel_files(ctx.root):
        if rel.endswith(SECRET_SCAN_SKIP_EXT):
            continue
        try:
            text = open(os.path.join(ctx.root, rel), encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        for label, rx in SECRET_PATTERNS:
            for m in rx.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                # exempt only this scanner's own pattern table, not any line that mentions re.compile
                if rel == SELF_REL and "re.compile(r" in text.splitlines()[line - 1]:
                    continue
                hits.append(f"{rel}:{line} {label}")
    return (not hits, f"possible secrets: {hits[:5]}" if hits else
            "no secret-shaped tokens in any tracked file")

def c19_stdlib_only(ctx):
    stdlib = getattr(sys, "stdlib_module_names", None)
    if stdlib is None:
        return (False, "python >= 3.10 required for the stdlib-only check")
    bad = []
    for rel in rel_files(ctx.root, exts=(".py",)):
        try:
            tree = ast.parse(open(os.path.join(ctx.root, rel), encoding="utf-8").read(), rel)
        except SyntaxError as e:
            bad.append(f"{rel}: syntax error {e.msg}")
            continue
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module]
            for n in names:
                if n.split(".")[0] not in stdlib:
                    bad.append(f"{rel}:{node.lineno} {n}")
    return (not bad, f"non-stdlib imports: {bad[:5]}" if bad else
            "all shipped scripts import the standard library only")


CHECKS = [
    ("01 required files", c01_required_files),
    ("02 attribution headers", c02_attribution_headers),
    ("03 rules catalog", c03_rules_catalog),
    ("04 goal identity", c04_goal_identity),
    ("05 graph integrity", c05_graph_integrity),
    ("06 dependencies acyclic", c06_dependencies),
    ("07 DoR lint", c07_dor_lint),
    ("08 gate citations", c08_gate_citations),
    ("09 skill inventory", c09_skill_inventory),
    ("10 generalization lint", c10_generalization_lint),
    ("11 link integrity", c11_link_integrity),
    ("12 branch naming", c12_branch_naming),
    ("13 forbidden literals", c13_forbidden_literals),
    ("14 activation binding", c14_activation_binding),
    ("15 registry/version sync", c15_registry_version_sync),
    ("16 renderer check", c16_renderer_check),
    ("17 trigger map skills", c17_trigger_map),
    ("18 secret scan", c18_secret_scan),
    ("19 stdlib-only scripts", c19_stdlib_only),
]


def run(root):
    ctx = Ctx(root)
    passed = 0
    for name, fn in CHECKS:
        try:
            ok, msg = fn(ctx)
        except Exception as e:
            ok, msg = False, f"check crashed: {e}"
        print(f"{'PASS' if ok else 'FAIL'} {name} — {msg}")
        passed += ok
    print(f"\nvalidate: {passed}/{len(CHECKS)} PASS")
    return passed == len(CHECKS)


# ------------------------------------------------------------------ self-test
def self_test():
    src = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    failures = []

    def seed_and_expect_fail(label, mutate):
        with tempfile.TemporaryDirectory() as tmp:
            dst = os.path.join(tmp, "repo")
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git"))
            mutate(dst)
            ctx = Ctx(dst)
            caught = []
            for name, fn in CHECKS:
                try:
                    ok, _msg = fn(ctx)
                except Exception:
                    ok = False
                if not ok:
                    caught.append(name)
            if caught:
                print(f"PASS self-test: {label} caught by {caught}")
            else:
                print(f"FAIL self-test: {label} NOT caught")
                failures.append(label)

    # green tree must pass first
    if not run(src):
        print("FAIL self-test: green tree does not validate")
        return 1

    def m_header(dst):
        p = os.path.join(dst, "core", "OWNERSHIP.md")
        open(p, "w").write("# no header here\n")
    seed_and_expect_fail("removed attribution header", m_header)

    def m_dangling(dst):
        p = os.path.join(dst, "docs", "goals", "tasks", "TASK-P00-001-repo-charter.md")
        t = open(p).read()
        open(p, "w").write(t.replace("depends_on: []", "depends_on: [TASK-P99-999-ghost]"))
    seed_and_expect_fail("dangling depends_on", m_dangling)

    def m_status(dst):
        p = os.path.join(dst, "docs", "goals", "system", "GOAL-SYS-senior-pmt-skills.md")
        t = open(p).read()
        open(p, "w").write(t.replace("status: IN_PROGRESS", "status: FINISHED"))
    seed_and_expect_fail("invalid status value", m_status)

    def m_gate(dst):
        p = os.path.join(dst, "docs", "goals", "tasks", "TASK-P00-001-repo-charter.md")
        t = open(p).read()
        open(p, "w").write(t.replace("gates: [DOC-01, GEN-01]", "gates: [DOC-01, ZZZ-99]"))
    seed_and_expect_fail("unknown gate citation", m_gate)

    def m_leak(dst):
        p = os.path.join(dst, "phases", "03_implementation", "entry.md")
        t = open(p).read()
        open(p, "w").write(t + "\nContact " + OWNER_MARKERS[0] + " for access.\n")
    seed_and_expect_fail("owner-marker leak in normative content", m_leak)

    def m_skill(dst):
        p = os.path.join(dst, "core", "skills", "SKILL-02", "SKILL.md")
        os.remove(p)
    seed_and_expect_fail("deleted skill file", m_skill)

    def m_link(dst):
        p = os.path.join(dst, "docs", "goals", "REGISTRY.md")
        t = open(p).read()
        open(p, "w").write(t + "\n[ghost](system/GOAL-SYS-ghost.md)\n")
    seed_and_expect_fail("broken relative link", m_link)

    def m_trigger(dst):
        p = os.path.join(dst, "core", "AUTO_ACTIVATION.md")
        t = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(t.replace("cost-optimization-finops", "cost-optimization-ghost"))
    seed_and_expect_fail("trigger map names unknown skill", m_trigger)

    def m_secret(dst):
        p = os.path.join(dst, "phases", "03_implementation", "entry.md")
        t = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(t + "\naws key: AKIA" + "ABCDEFGHIJKLMNOP\n")
    seed_and_expect_fail("secret-shaped token committed", m_secret)

    def m_pgp(dst):
        p = os.path.join(dst, "phases", "03_implementation", "entry.md")
        t = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(t + "\n-----BEGIN PGP " + "PRIVATE KEY BLOCK-----\n")
    seed_and_expect_fail("PGP private key block committed", m_pgp)

    def m_secret_disguised(dst):
        p = os.path.join(dst, "bin", "render_goal_prompt.py")
        t = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(t + "\nTOKEN = 'ghp_" + "A" * 36 + "'  # used with re.compile\n")
    seed_and_expect_fail("secret hidden behind an exemption-looking comment", m_secret_disguised)

    def m_import(dst):
        p = os.path.join(dst, "bin", "render_goal_prompt.py")
        t = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write("import requests\n" + t)
    seed_and_expect_fail("non-stdlib import in a shipped script", m_import)

    # the CLI must never report green for a root it did not validate
    with tempfile.TemporaryDirectory() as tmp:
        missing = os.path.join(tmp, "does-not-exist")
        for label, args in (("nonexistent --root", ["--root", missing]),
                            ("stray positional argument", [missing])):
            try:
                code = main(args)
            except SystemExit as e:
                code = e.code
            if code == 0:
                print(f"FAIL self-test: {label} returned exit 0")
                failures.append(label)
            else:
                print(f"PASS self-test: {label} rejected (exit {code})")

    if failures:
        print(f"\nself-test: {len(failures)} seeded violation(s) NOT caught: {failures}")
        return 1
    print("\nself-test: all 12 seeded violation classes detected; 2 CLI misuse cases rejected")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Validate the Senior-PMT-SKILLS repository structure.")
    ap.add_argument("--root", help="repository root to validate (default: this checkout)")
    ap.add_argument("--self-test", action="store_true", help="seed violations into a temp copy")
    args = ap.parse_args(sys.argv[1:] if argv is None else argv)  # unknown args exit 2, never green
    if args.self_test:
        return self_test()
    root = os.path.abspath(args.root) if args.root else ROOT
    if not os.path.isdir(root):
        print(f"ERROR: --root {root} is not a directory; nothing validated", file=sys.stderr)
        return 2
    return 0 if run(root) else 1


if __name__ == "__main__":
    sys.exit(main())
