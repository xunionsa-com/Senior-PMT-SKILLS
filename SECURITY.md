> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Security policy

## Scope

This repository is a methodology: Markdown content plus two Python tools
(`bin/render_goal_prompt.py`, `validators/validate.py`). Both tools are standard-library
only, make no network calls, and execute no external input (no eval/exec, no subprocess
of user-supplied strings).

## Guarantees enforced by CI

- No secrets, tokens, or credentials in any text file (validator check #18, pattern scan).
- No non-stdlib imports in shipped scripts under `bin/` and `validators/` (validator check #18).
- No `alert`/`confirm`/`prompt`-style blocking calls (validator check #13).

## Reporting a vulnerability

Open a private security advisory on the GitHub repository (Security tab →
"Report a vulnerability"). Do not open a public issue for exploitable findings.

## Supply chain

Zero runtime dependencies by design. CI uses only `actions/checkout` and
`actions/setup-python` pinned to major versions.
