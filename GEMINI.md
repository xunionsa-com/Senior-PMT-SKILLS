> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# GEMINI.md

This repository uses **Senior-PMT-SKILLS** (goal-driven engineering OS). Entry point: `ENTRY.md`.

Context for Gemini:

- All work executes against named goals in `docs/goals/` (see `docs/goals/REGISTRY.md`).
- Render before acting: `python3 bin/render_goal_prompt.py --goal <GOAL-ID>` produces the
  complete prompt package (goal spec + cited rules verbatim + auto-bound skills + protocol).
- Rules catalog: `core/RULES.md`; precedence SEC > DOD > GEN-03 > IMP > DOC/AUD.
- Implicit activation: `core/AUTO_ACTIVATION.md` binds delegates by context automatically.
- Quality gate: `python3 validators/validate.py` (16 checks) must pass; attach raw output.
- Branching: `feat/<goal-id>`; one goal = one branch = one PR.
- Goals with `requires_human_act: true` stop for human confirmation (see `core/HUMAN_ACTS.md`).
