> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P03-001-core-governance-docs
name: core-governance-docs
level: task
parent: GOAL-P03-implementation
phase: 03_implementation
status: DONE
classification: HIGH
depends_on: []
skills: [SKILL-02]
gates: [GEN-02, DOC-01]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p03-001-core-governance-docs
---

## Objective

Author core/: RULES.md (13 families, ADMR lineage), PHASE_MODEL.md, META_RULES.md, AUTO_ACTIVATION.md, HUMAN_ACTS.md, OWNERSHIP.md, COMPLIANCE_MATRIX.md.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- 7 core docs

**Out of scope:**
- skills transformation

## Inputs

- P02 designs

## Deliverables

- core/ complete

## Acceptance

- RULES.md has 13 families, every rule ID + severity + verification
- precedence stated in ENTRY.md

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
