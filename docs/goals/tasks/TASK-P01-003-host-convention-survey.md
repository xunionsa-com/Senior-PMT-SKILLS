> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P01-003-host-convention-survey
name: host-convention-survey
level: task
parent: GOAL-P01-analysis-requirements
phase: 01_analysis_requirements
status: DONE
classification: HIGH
depends_on: [TASK-P01-001-source-repo-audit]
skills: [SKILL-03]
gates: [GEN-03]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p01-003-host-convention-survey
---

## Objective

Verify which AI hosts auto-read which repo convention files (D24): AGENTS.md, CLAUDE.md, GEMINI.md; classify the rest as shim or export targets.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- verified conventions only
- tier assignment per host

**Out of scope:**
- writing adapters

## Inputs

- host documentation

## Deliverables

- adapters/hosts/README.md policy

## Acceptance

- ≥ 3 native conventions verified
- 0 unverified shims shipped

## Evidence

- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
