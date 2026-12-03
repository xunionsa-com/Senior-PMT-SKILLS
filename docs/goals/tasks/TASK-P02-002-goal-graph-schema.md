> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P02-002-goal-graph-schema
name: goal-graph-schema
level: task
parent: GOAL-P02-architecture-design
phase: 02_architecture_design
status: DONE
classification: HIGH
depends_on: [TASK-P02-001-three-tier-architecture]
skills: [SKILL-07]
gates: [DOC-03]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p02-002-goal-graph-schema
---

## Objective

Define the goal node schema (frontmatter fields, body sections), ID grammar, and status state machine (D8–D19).

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- schema
- state machine
- ID grammar

**Out of scope:**
- the renderer

## Inputs

- architecture

## Deliverables

- core/PHASE_MODEL.md §§1–5

## Acceptance

- schema covers ≥ 15 frontmatter fields
- state machine has 11 states

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
