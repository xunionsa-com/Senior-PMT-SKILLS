> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P04-002-render-check-all-goals
name: render-check-all-goals
level: task
parent: GOAL-P04-testing-quality
phase: 04_testing_quality
status: DONE
classification: HIGH
depends_on: [TASK-P03-005-prompt-renderer]
skills: [SKILL-04]
gates: [TST-02]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p04-002-render-check-all-goals
---

## Objective

Run bin/render_goal_prompt.py --check across the whole graph; every goal renders with resolvable gates and bindings.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- --check run

**Out of scope:**
- render quality review

## Inputs

- renderer
- goal graph

## Deliverables

- render check output

## Acceptance

- 35/35 goals render
- 0 unknown gate IDs

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
