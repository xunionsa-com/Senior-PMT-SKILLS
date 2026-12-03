> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P02-003-implicit-activation-design
name: implicit-activation-design
level: task
parent: GOAL-P02-architecture-design
phase: 02_architecture_design
status: DONE
classification: HIGH
depends_on: [TASK-P02-002-goal-graph-schema]
skills: [SKILL-07]
gates: [GEN-03]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p02-003-implicit-activation-design
---

## Objective

Design the 4-layer implicit binding (D18): constitutional, always-on delegates, context trigger map, explicit skills; no opt-out.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- layer order
- trigger map
- token discipline

**Out of scope:**
- validator check #14

## Inputs

- goal schema

## Deliverables

- core/AUTO_ACTIVATION.md

## Acceptance

- trigger map has ≥ 10 rows
- 3 always-on delegates named

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
