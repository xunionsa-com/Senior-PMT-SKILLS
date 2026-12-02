> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# AGENTS.md — instructions for AI agents working in this repository

Read `ENTRY.md` first and follow its startup protocol. Summary for agents:

1. Read `ENTRY.md` → `core/RULES.md` → `core/PHASE_MODEL.md` → `RULES_HINTS.md` → `docs/goals/REGISTRY.md`.
2. Precedence: **SEC > DOD > GEN-03 > IMP > DOC/AUD**. Never fake completion — BLOCKED with
   evidence is a valid status (GEN-03).
3. Every unit of work is a goal in `docs/goals/`. Render its execution package with
   `python3 bin/render_goal_prompt.py --goal <GOAL-ID>` before starting.
4. One goal = one branch = one PR: branch name `feat/<goal-id>` (VCS-01).
5. Rules and skills bind implicitly per `core/AUTO_ACTIVATION.md` — do not wait to be asked.
6. Before claiming done: `python3 validators/validate.py` must exit 0; paste raw output (GEN-04).
7. Goals flagged `requires_human_act: true` pause for explicit human confirmation
   (`core/HUMAN_ACTS.md`).
