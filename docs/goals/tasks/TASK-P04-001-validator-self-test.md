> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P04-001-validator-self-test
name: validator-self-test
level: task
parent: GOAL-P04-testing-quality
phase: 04_testing_quality
status: DONE
classification: HIGH
depends_on: [TASK-P03-006-validator]
skills: [SKILL-04]
gates: [TST-01]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p04-001-validator-self-test
---

## Objective

Prove the validator: run --self-test; confirm seeded violations (dangling rule ID, missing header, bad status, broken link, owner-marker leak) are all caught.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- self-test run

**Out of scope:**
- fixing the validator beyond test-driven fixes

## Inputs

- validator

## Deliverables

- self-test raw output

## Acceptance

- 5/5 seeded violations detected
- 0 false positives on green tree

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
