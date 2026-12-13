> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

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
| Testing | `python3 validators/validate.py` (19 checks) + `--self-test` + `bin/render_goal_prompt.py --check` |
| Secrets | none required; no credentials, tokens, or network calls anywhere |

## Rule bindings (examples)

- **GEN-04** (raw output evidence): paste full `validators/validate.py` stdout into the session log / PR body.
- **DOD gates**: for this repo, "0 build errors" = validator exit 0; "tests pass" = self-test + render check green.
- **IMP-04** (no alert/confirm/prompt): enforced by validator check #13 over all script files.
- **SEC-01** (no secrets): enforced by validator check #18 secret-pattern scan (#19 keeps scripts stdlib-only).
- **DOC-05** (docs in same commit): CHANGELOG.md and docs/goals/ statuses updated in the same commit as the change.
- **VCS-01**: branch name must equal `feat/<goal-id>` — enforced by validator check #9.

## Adding a project-specific check

Drop additional checks into your own repo's validator fork — see `validators/validate.py`
(`CHECKS` list). Keep the 19 canonical checks intact so cross-repo results stay comparable.

## Performance budgets (DOD-07 defaults)

Defaults restored from the predecessor ADMR `core/01_definition_of_done.md`. A project may
tighten these in its own adapter. It must not loosen them without the user's approval
(see CORE-09 §9.4 in the predecessor).

- API reads: p95 ≤ 500 ms
- API writes: p95 ≤ 800 ms
- Page interactive: ≤ 3 s on throttled 4G
- Time to first byte: ≤ 600 ms
- Frontend bundle: first load ≤ 250 KB gzipped (web) unless justified

This repository ships Markdown and stdlib Python tools only, so these budgets do not measure its own code.
They apply to any product that adopts the methodology.
