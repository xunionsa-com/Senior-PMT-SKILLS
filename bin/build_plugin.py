#!/usr/bin/env python3
# Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of Senior-PMT-SKILLS
"""Build the Senior-PMT-SKILLS Claude plugin from the repository sources.

Standard library only. Source of truth stays in core/, phases/ and ENTRY.md;
this script only copies and renames. Output (default, committed:
plugins/senior-pmt-skills/, the folder .claude-plugin/marketplace.json points to)

    .claude-plugin/plugin.json            manifest (name, version, description)
    skills/<lowercased-name>/SKILL.md     one folder per skill, folder == name
    skills/senior-pmt-entry/SKILL.md      ENTRY.md as the entry skill
    skills/senior-pmt-entry/reference/    core rules the entry skill points to

Skill names are lowercased because the claude.ai skill rules require lowercase
letters, digits and hyphens (max 64 characters), and the folder must match the
name. The repository keeps its uppercase names (SKILL-01 ...); only the built
copy is renamed.

Usage:
    python3 bin/build_plugin.py                # rebuild plugins/senior-pmt-skills/ (commit the result)
    python3 bin/build_plugin.py --zip          # also write dist/senior-pmt-skills-<version>.zip (git-ignored)
    python3 bin/build_plugin.py --check        # fail if the committed plugin differs from a fresh build
    python3 bin/build_plugin.py --out <dir>    # build somewhere else (no --check)

Exit code 0 on success, 1 on any validation failure or drift.
"""
from __future__ import annotations

import argparse
import filecmp
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMITTED = ROOT / "plugins" / "senior-pmt-skills"  # the folder marketplace.json points to
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)
NAME_LINE_RE = re.compile(r"^name:[ \t]*.*$", re.M)
DESC_LINE_RE = re.compile(r"^description:[ \t]*(.+)$", re.M)
RESERVED = ("anthropic", "claude")
PLUGIN_NAME = "senior-pmt-skills"
ENTRY_NAME = "senior-pmt-entry"
CORE_REFERENCES = ["core/RULES.md", "core/PHASE_MODEL.md", "core/AUTO_ACTIVATION.md"]


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def read_frontmatter(path: Path) -> tuple[str, str]:
    """Return (name, description) from the YAML-like frontmatter block."""
    text = path.read_text(encoding="utf-8")
    m = FM_RE.match(text)
    if not m:
        raise ValueError("no frontmatter block")
    block = m.group(1)
    name_m = re.search(r"^name:[ \t]*(.+)$", block, re.M)
    desc_m = DESC_LINE_RE.search(block)
    if not name_m:
        raise ValueError("frontmatter has no name")
    name = name_m.group(1).strip().strip('"').strip("'")
    desc = desc_m.group(1).strip().strip('"').strip("'") if desc_m else ""
    return name, desc


def rewrite_name(text: str, new_name: str) -> str:
    m = FM_RE.match(text)
    if not m:
        raise ValueError("no frontmatter block")
    block = m.group(1)
    new_block = NAME_LINE_RE.sub(f"name: {new_name}", block, count=1)
    return new_block.join([text[: m.start(1)], text[m.end(1):]])


def collect_skill_dirs() -> list[Path]:
    dirs: list[Path] = []
    dirs += sorted(p.parent for p in (ROOT / "core" / "skills").glob("*/SKILL.md"))
    for phase in sorted((ROOT / "phases").glob("*")):
        dirs += sorted(p.parent for p in (phase / "skills").glob("*/SKILL.md"))
    return dirs


def author_name() -> str:
    """Read the author's name from the attribution line in ENTRY.md (single source)."""
    m = re.search(r"Author:\s*(Eng\.[^\u2014\u00b7\n]+?)\s*[\u2014\u00b7]", (ROOT / "ENTRY.md").read_text(encoding="utf-8"))
    if not m:
        raise ValueError("ENTRY.md attribution line not found")
    return m.group(1).strip()


def build(out: Path, make_zip: bool) -> int:
    errors: list[str] = []
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if out.exists():
        shutil.rmtree(out)
    (out / ".claude-plugin").mkdir(parents=True)
    (out / "skills").mkdir(parents=True)

    seen: dict[str, Path] = {}
    built = 0
    for src_dir in collect_skill_dirs():
        try:
            name, desc = read_frontmatter(src_dir / "SKILL.md")
        except ValueError as exc:
            fail(errors, f"{src_dir.relative_to(ROOT)}: {exc}")
            continue
        target = name.lower()
        if not NAME_RE.match(target):
            fail(errors, f"{src_dir.relative_to(ROOT)}: name '{target}' invalid (lowercase letters, digits, hyphens; max 64)")
        if any(r in target for r in RESERVED):
            fail(errors, f"{src_dir.relative_to(ROOT)}: name '{target}' contains a reserved word")
        if not desc or len(desc) > 1024:
            fail(errors, f"{src_dir.relative_to(ROOT)}: description must be non-empty and at most 1024 characters (got {len(desc)})")
        if target in seen:
            fail(errors, f"duplicate skill name '{target}': {seen[target].relative_to(ROOT)} and {src_dir.relative_to(ROOT)}")
            continue
        seen[target] = src_dir
        if not NAME_RE.match(target):
            continue
        dst = out / "skills" / target
        shutil.copytree(src_dir, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        skill_md = dst / "SKILL.md"
        skill_md.write_text(rewrite_name(skill_md.read_text(encoding="utf-8"), target), encoding="utf-8", newline="")
        built += 1

    # Entry skill: ENTRY.md as SKILL.md, with its core references bundled.
    entry_dir = out / "skills" / ENTRY_NAME
    (entry_dir / "reference").mkdir(parents=True)
    entry_body = (ROOT / "ENTRY.md").read_text(encoding="utf-8")
    entry_fm = (
        "---\n"
        f"name: {ENTRY_NAME}\n"
        "description: \"Entry point for the Senior-PMT-SKILLS goal-driven engineering methodology. "
        "Use first in any software project: it sets the mandatory startup order, the precedence rules, "
        "and which skill applies to each phase. Triggers: senior pmt, methodology, startup, goal, phase, "
        "rules, ADMR.\"\n"
        "---\n\n"
    )
    (entry_dir / "SKILL.md").write_text(entry_fm + entry_body, encoding="utf-8")
    for rel in CORE_REFERENCES:
        src = ROOT / rel
        if not src.exists():
            fail(errors, f"missing core reference: {rel}")
            continue
        shutil.copy2(src, entry_dir / "reference" / src.name)
    built += 1

    # SessionStart hook: applies the entry rules automatically in every session.
    hooks_dir = out / "hooks"
    hooks_dir.mkdir()
    shutil.copy2(ROOT / "bin" / "plugin_session_start.py", hooks_dir / "session_start.py")
    hooks_cfg = {
        "description": "Applies the Senior-PMT-SKILLS entry rules at the start of each session.",
        "hooks": {
            "SessionStart": [
                {
                    "matcher": "startup|resume|clear|compact",
                    "hooks": [
                        {
                            "type": "command",
                            "command": "python3",
                            "args": ["${CLAUDE_PLUGIN_ROOT}/hooks/session_start.py"],
                            "timeout": 10,
                        }
                    ],
                }
            ]
        },
    }
    (hooks_dir / "hooks.json").write_text(json.dumps(hooks_cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    manifest = {
        "name": PLUGIN_NAME,
        "version": version,
        "author": {"name": author_name()},
        "description": "Goal-driven software engineering methodology (Senior-PMT-SKILLS): phase skills for requirements, architecture, implementation, testing, security, release and operations.",
    }
    (out / ".claude-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Self-check of the built tree.
    for skill_dir in sorted((out / "skills").glob("*")):
        md = skill_dir / "SKILL.md"
        if not md.exists():
            fail(errors, f"built folder has no SKILL.md: {skill_dir.relative_to(out)}")
            continue
        name, desc = read_frontmatter(md)
        if name != skill_dir.name:
            fail(errors, f"folder '{skill_dir.name}' does not match skill name '{name}'")
    json.loads((out / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    json.loads((out / "hooks" / "hooks.json").read_text(encoding="utf-8"))

    # The marketplace entry must point at this plugin and carry the same name and version.
    try:
        mkt = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
        entries = [p for p in mkt.get("plugins", []) if p.get("name") == PLUGIN_NAME]
        if len(entries) != 1:
            fail(errors, f"marketplace.json must list plugin '{PLUGIN_NAME}' exactly once")
        else:
            src = (ROOT / entries[0]["source"]).resolve()
            if src != COMMITTED.resolve() and out == COMMITTED.resolve():
                fail(errors, f"marketplace.json source {entries[0]['source']} is not plugins/{PLUGIN_NAME}")
            if entries[0].get("version") != version:
                fail(errors, f"marketplace.json plugin version {entries[0].get('version')} != VERSION {version}")
    except (OSError, ValueError, KeyError) as exc:
        fail(errors, f"marketplace.json unreadable: {exc}")

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        print(f"build FAILED with {len(errors)} error(s); output left at {out}", file=sys.stderr)
        return 1

    print(f"built {built} skills (+ entry skill) into {out} — plugin {PLUGIN_NAME} {version}")

    if make_zip:
        dist = ROOT / "dist"
        dist.mkdir(exist_ok=True)
        zpath = dist / f"{PLUGIN_NAME}-{version}.zip"
        if zpath.exists():
            zpath.unlink()
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(out.rglob("*")):
                if f.is_file():
                    zf.write(f, Path(PLUGIN_NAME, f.relative_to(out)).as_posix())
        print(f"zip written: {zpath}")
    return 0


def trees_equal(a: Path, b: Path) -> bool:
    def files(root: Path) -> dict[str, bytes]:
        # Compare with line endings normalised: a Windows checkout may hold CRLF while the index holds LF.
        return {p.relative_to(root).as_posix(): p.read_bytes().replace(b"\r\n", b"\n") for p in root.rglob("*") if p.is_file()}
    return files(a) == files(b)


def check() -> int:
    """Rebuild into a temp folder and compare with the committed plugin."""
    tmp = Path(tempfile.mkdtemp(prefix="senior-pmt-plugin-check-"))
    try:
        fresh = tmp / PLUGIN_NAME
        rc = build(fresh, make_zip=False)
        if rc != 0:
            return rc
        if not COMMITTED.exists():
            print(f"ERROR: {COMMITTED} is missing; run bin/build_plugin.py and commit it", file=sys.stderr)
            return 1
        if not trees_equal(fresh, COMMITTED):
            print(f"ERROR: {COMMITTED.relative_to(ROOT)} differs from a fresh build; run bin/build_plugin.py and commit", file=sys.stderr)
            return 1
        print(f"committed plugin matches a fresh build ({COMMITTED.relative_to(ROOT)})")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(COMMITTED), help="output folder (default: the committed plugin)")
    ap.add_argument("--zip", action="store_true", help="also write dist/senior-pmt-skills-<version>.zip")
    ap.add_argument("--check", action="store_true", help="fail if the committed plugin differs from a fresh build")
    args = ap.parse_args()
    if args.check:
        return check()
    return build(Path(args.out).resolve(), args.zip)


if __name__ == "__main__":
    sys.exit(main())
