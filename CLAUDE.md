> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# CLAUDE.md

This repository follows the **Senior-PMT-SKILLS** methodology. Read `ENTRY.md` and follow it
exactly. Key bindings for Claude:

- Startup: `ENTRY.md` → `core/RULES.md` → `core/PHASE_MODEL.md` → `RULES_HINTS.md` → `docs/goals/REGISTRY.md`.
- Work unit = a goal file; get the full execution package via
  `python3 bin/render_goal_prompt.py --goal <GOAL-ID>`.
- Precedence: SEC > DOD > GEN-03 > IMP > DOC/AUD. No placeholders (GEN-02); never fake
  completion (GEN-03); raw command output for every claim (GEN-04).
- Implicit skill/rule activation per `core/AUTO_ACTIVATION.md` — no opt-out.
- DoD gates: validator green (`python3 validators/validate.py`), zero dead elements,
  docs in the same commit.
- Branch per goal: `feat/<goal-id>`; one PR per goal with gates evidenced.
- Human acts (`core/HUMAN_ACTS.md`) require explicit human confirmation — prepare, show, wait.
