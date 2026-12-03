> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P03-004-goal-templates
name: goal-templates
level: task
parent: GOAL-P03-implementation
phase: 03_implementation
status: DONE
classification: HIGH
depends_on: [TASK-P02-002-goal-graph-schema]
skills: []
gates: [DOC-03]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p03-004-goal-templates
---

## Objective

Author core/templates/TEMPLATE_goal_{system,phase,task}.md matching the PHASE_MODEL anatomy exactly.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- 3 goal templates

**Out of scope:**
- other templates

## Inputs

- goal schema

## Deliverables

- core/templates/

## Acceptance

- 3/3 templates parse under the mini-frontmatter subset
- body sections in anatomy order

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
