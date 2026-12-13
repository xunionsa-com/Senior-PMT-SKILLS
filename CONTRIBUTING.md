> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Contributing to Senior-PMT-SKILLS

Thank you for helping. This repository is a methodology: Markdown content plus two stdlib-only
Python tools. A change is accepted when the validator is green and the change is evidenced.

## Before you start

1. Read `ENTRY.md` (the startup protocol) and `core/RULES.md` (the rule catalog).
2. For a rule change, read `core/META_RULES.md`. Rules change only by amendment (ADR), never by an edit alone.
3. Open an issue first for anything larger than a typo or a single-skill fix.

## Workflow

- **Branch:** `feat/<goal-id>-<slug>`, `fix/<id>-<slug>`, `docs/<slug>`, or `chore/<slug>` (VCS-01). Branch from `main`.
- **Commits:** conventional commits, `type(scope): subject` (VCS-03). One logical change per commit.
  Example: `fix(validator): accept 2-letter rule families`.
- **Docs in the same commit** as the code or content they describe (DOC-05).
- **Version:** every change ships with a `VERSION` bump and a `CHANGELOG.md` entry in the same commit (META_RULES #3, D27).
  Patch for clarifications, minor for new content or new rules, major for changed numbers or a license change.
- **Rule changes** (anything in `core/RULES.md`): add an ADR in `docs/design-decisions/README.md` first, then change the rule.
  An amendment may never weaken a gate to make a current violation pass.

## Before you open a pull request

Run all three checks from the repository root. They must pass:

```
python3 validators/validate.py                  # 18 checks, exit 0
python3 validators/validate.py --self-test      # seeded violations must all be caught
python3 bin/render_goal_prompt.py --check       # every goal renders
```

Paste the raw output into the pull request description (GEN-04). Do not claim a result you did not run.

## Pull request

- Title in conventional-commit form. Body: what changed, why, what a reviewer should check.
- One goal, one branch, one pull request where a goal exists (VCS-01).
- CI (`validate` workflow) must be green before merge.

## Scope rules

- **Generalized content.** Normative text must not name a particular owner, machine, sandbox path, or
  assumed environment (D23). The validator's generalization lint enforces this for owner markers.
- **Host adapters.** Add a host shim only against a convention you verified in that host's official
  documentation. Cite the source in the pull request (D24). Unverified shims are not accepted.
- **Human acts.** Changes that need a human decision or act (for example, publishing to a public
  registry, or destructive production operations) are listed in `core/HUMAN_ACTS.md`. Do not perform them in a pull request.
- **No secrets.** No credentials, tokens, private keys, or `.env` files (SEC-01).

## Licensing of contributions

The repository is MIT-licensed (see `LICENSE`). By submitting a contribution you agree that it is
provided under the same MIT license. Keep the attribution header on new Markdown and Python files
(the validator checks it).

## Reporting security issues

Do not open a public issue for an exploitable problem. Use the private security advisory feature on GitHub
(see `SECURITY.md`).
