> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P03-002-skill-transformation
name: skill-transformation
level: task
parent: GOAL-P03-implementation
phase: 03_implementation
status: DONE
classification: HIGH
depends_on: []
skills: [SKILL-02]
gates: [GEN-02, DOC-03]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p03-002-skill-transformation
---

## Objective

Transform 14 pro skills + 2 orchestrators + 16 delegate skills into the repo format: frontmatter + attribution header, generalized content, colocated per the §11 map.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- 32 skill files
- enriched descriptions with triggers

**Out of scope:**
- phase folders

## Inputs

- source skills

## Deliverables

- core/skills/ + phases/*/skills/

## Acceptance

- 32/32 skills transformed
- SKILL-01 regeneration byte-exact vs remote

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
