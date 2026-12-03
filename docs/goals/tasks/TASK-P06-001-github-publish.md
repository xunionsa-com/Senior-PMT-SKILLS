> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P06-001-github-publish
name: github-publish
level: task
parent: GOAL-P06-release-deployment
phase: 06_release_deployment
status: IN_PROGRESS
classification: HIGH
depends_on: [TASK-P04-003-generalization-lint-audit, TASK-P05-002-content-threat-review]
skills: []
gates: [VCS-03, DOD-09]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p06-001-github-publish
---

## Objective

Push the validator-green tree to xunionsa-com/Senior-PMT-SKILLS (public, main) in one commit per logical batch; verify remote == local by spot-hash after the final batch.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- all repo files except the deferred CI workflow
- batched commits ≤ 46KB payload

**Out of scope:**
- the CI workflow file (P06-003)
- release tagging (P06-004)

## Inputs

- green validator run
- GitHub MCP push_files

## Deliverables

- 26/155 files already on remote at cb57778b; remainder rebuilt and pushed

## Acceptance

- 100% of non-deferred files on remote
- spot-hash ≥ 5 files match
- GPL-3.0 detected by GitHub

## Evidence

- 26 files pushed through cb57778b (verified via GitHub MCP 2026-12-03)
- remainder lost locally in the wipe; see TASK-P06-002
