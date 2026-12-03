> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P01-002-generalization-requirements
name: generalization-requirements
level: task
parent: GOAL-P01-analysis-requirements
phase: 01_analysis_requirements
status: DONE
classification: HIGH
depends_on: [TASK-P01-001-source-repo-audit]
skills: [SKILL-14]
gates: [GEN-06]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p01-002-generalization-requirements
---

## Objective

Define generalization rules (D23): no owner markers in normative content, no assumed environment, attribution confined to LICENSE/AUTHORS/NOTICE/headers (D25).

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- owner-marker list for the lint
- environment-binding rules

**Out of scope:**
- implementing the lint

## Inputs

- source audit

## Deliverables

- generalization lint spec

## Acceptance

- lint spec enumerates ≥ 3 forbidden marker classes
- attribution whitelist = 4 locations

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
