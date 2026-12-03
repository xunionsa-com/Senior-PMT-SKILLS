> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P03-005-prompt-renderer
name: prompt-renderer
level: task
parent: GOAL-P03-implementation
phase: 03_implementation
status: DONE
classification: HIGH
depends_on: [TASK-P02-003-implicit-activation-design]
skills: []
gates: [IMP-01]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p03-005-prompt-renderer
---

## Objective

Implement bin/render_goal_prompt.py: stdlib-only renderer assembling the 4 binding layers deterministically; --goal/--phase/--check/--list.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- renderer
- trigger-map parser
- gate expansion DOD-01..06 ranges

**Out of scope:**
- validator

## Inputs

- AUTO_ACTIVATION + RULES + goal schema

## Deliverables

- bin/render_goal_prompt.py

## Acceptance

- renders 35/35 goals without network (--check green)
- 0 unknown gate IDs tolerated: any unknown ID raises

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
