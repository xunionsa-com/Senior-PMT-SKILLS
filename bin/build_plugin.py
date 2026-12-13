#!/usr/bin/env python3
# Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of Senior-PMT-SKILLS
"""Build the Senior-PMT-SKILLS Claude plugin from the repository sources.

Standard library only. Source of truth stays in core/, phases/ and ENTRY.md;
this script only copies and renames. Output (default: dist/senior-pmt-skills/)

    .claude-plugin/plugin.json            manifest (name, version, description)
    skills/<lowercased-name>/SKILL.md     one folder per skill, folder == name
    skills/senior-pmt-entry/SKILL.md      ENTRY.md as the entry skill
    skills/senior-pmt-entry/reference/    core rules the entry skill points to

Skill names are lowercased because the claude.ai skill rules require lowercase
letters, digits and hyphens (max 64 characters), and the folder must match the
name. The repository keeps its uppercase names (SKILL-01 ...); only the built
copy is renamed.

Usage:
    python3 bin/build_plugin.py                # build into dist/senior-pmt-skills/
    python3 bin/build_plugin.py --zip          # also write dist/senior-pmt-skills-<version>.zip
    python3 bin/build_plugin.py --out <dir>    # build somewhere else

Exit code 0 on success, 1 on any validation failure.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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

    manifest = {
        "name": PLUGIN_NAME,
        "version": version,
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

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        print(f"build FAILED with {len(errors)} error(s); output left at {out}", file=sys.stderr)
        return 1

    print(f"built {built} skills (+ entry skill) into {out} — plugin {PLUGIN_NAME} {version}")

    if make_zip:
        zpath = out.parent / f"{PLUGIN_NAME}-{version}.zip"
        if zpath.exists():
            zpath.unlink()
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(out.rglob("*")):
                if f.is_file():
                    zf.write(f, f.relative_to(out.parent).as_posix())
        print(f"zip written: {zpath}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "dist" / PLUGIN_NAME), help="output folder")
    ap.add_argument("--zip", action="store_true", help="also write a zip next to the output folder")
    args = ap.parse_args()
    return build(Path(args.out).resolve(), args.zip)


if __name__ == "__main__":
    sys.exit(main())
