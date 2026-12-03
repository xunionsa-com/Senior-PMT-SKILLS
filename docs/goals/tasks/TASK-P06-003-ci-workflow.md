> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P06-003-ci-workflow
name: ci-workflow
level: task
parent: GOAL-P06-release-deployment
phase: 06_release_deployment
status: BLOCKED-EXTERNAL
classification: HIGH
depends_on: [TASK-P06-001-github-publish]
skills: []
gates: [VCS-02]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p06-003-ci-workflow
---

## Objective

Add .github/workflows/validate.yml running the 16-check validator on every PR (L5). Deferred: the OAuth token lacks the workflow scope (403); the owner adds the file via the GitHub web UI or re-authorizes with workflow scope. No workarounds.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- workflow YAML (authored, ready to paste)

**Out of scope:**
- token escalation attempts

## Inputs

- validators/validate.py

## Deliverables

- .github/workflows/validate.yml content in repo docs

## Acceptance

- CI green on a test PR within 1 day of the owner adding the file

## Evidence

- 403 evidence recorded in session files; owner action tracked in docs/goals/EXTERNAL_DEPS.md
