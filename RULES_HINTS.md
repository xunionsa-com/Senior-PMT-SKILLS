> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# RULES_HINTS.md — stack adapter for THIS repository

This file binds the framework-agnostic rules in `core/RULES.md` to this repository's own
stack (GEN-06). **Adopting projects:** copy `adapters/RULES_HINTS.template.md` instead — this
file is Senior-PMT-SKILLS' own adapter and only describes this repo.

## Stack of this repository

| Concern | Binding |
|---|---|
| Content | Markdown (GitHub-flavored); YAML frontmatter in goal files |
| Tooling | Python 3, **standard library only** (`bin/`, `validators/`) — zero third-party dependencies |
| VCS | git + GitHub; branches `feat/<goal-id>`; one goal = one branch = one PR |
| CI | `.github/workflows/validate.yml` runs `validators/validate.py` on every PR |
| Testing | `python3 validators/validate.py` (16 checks) + `--self-test` + `bin/render_goal_prompt.py --check` |
| Secrets | none required; no credentials, tokens, or network calls anywhere |

## Rule bindings (examples)

- **GEN-04** (raw output evidence): paste full `validators/validate.py` stdout into the session log / PR body.
- **DOD gates**: for this repo, "0 build errors" = validator exit 0; "tests pass" = self-test + render check green.
- **IMP-04** (no alert/confirm/prompt): enforced by validator check #16 over all script files.
- **SEC-01** (no secrets): enforced by validator check #16 secret-pattern scan.
- **DOC-05** (docs in same commit): CHANGELOG.md and docs/goals/ statuses updated in the same commit as the change.
- **VCS-01**: branch name must equal `feat/<goal-id>` — enforced by validator check #9.

## Adding a project-specific check

Drop additional checks into your own repo's validator fork — see `validators/validate.py`
(`CHECKS` list). Keep the 16 canonical checks intact so cross-repo results stay comparable.
