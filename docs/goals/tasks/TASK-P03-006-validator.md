> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P03-006-validator
name: validator
level: task
parent: GOAL-P03-implementation
phase: 03_implementation
status: DONE
classification: HIGH
depends_on: [TASK-P03-004-goal-templates]
skills: []
gates: [DOD-01, GEN-04]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p03-006-validator
---

## Objective

Implement validators/validate.py: 16 mechanical checks + --self-test that seeds violations and must detect them.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- 16 checks
- self-test harness

**Out of scope:**
- CI workflow (separate task)

## Inputs

- templates + graph schema

## Deliverables

- validators/validate.py

## Acceptance

- 16/16 PASS on a green tree
- self-test detects ≥ 5 seeded violation classes

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
