> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P00-001-repo-charter
name: repo-charter
level: task
parent: GOAL-P00-goal-definition
phase: 00_goal_definition
status: DONE
classification: HIGH
depends_on: []
skills: []
gates: [DOC-01, GEN-01]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p00-001-repo-charter
---

## Objective

Charter the build: name (D5), classification CRITICAL, success metrics, canonical paths.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- Name + classification recorded
- Success metrics falsifiable

**Out of scope:**
- anything phase 01+

## Inputs

- design spec DRAFT

## Deliverables

- system goal file
- docs/design-decisions/README.md

## Acceptance

- System goal passes DoR lint
- metrics numeric: 100% publish, 16/16 validator

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
