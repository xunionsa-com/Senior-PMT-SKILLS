> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

---
id: TASK-P06-004-release-tag-v1-0-0
name: release-tag-v1-0-0
level: task
parent: GOAL-P06-release-deployment
phase: 06_release_deployment
status: DONE
classification: HIGH
depends_on: [TASK-P06-001-github-publish]
skills: []
gates: [VCS-05, DOC-06]
estimate: "1 session"
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/task-p06-004-release-tag-v1-0-0
---

## Objective

Tag v1.0.0 on main after the publish completes and remote == local is verified; CHANGELOG entry already present (1.0.0).

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- git tag + GitHub release notes

**Out of scope:**
- v1.1.0 scope

## Inputs

- completed publish

## Deliverables

- v1.0.0 tag + release

## Acceptance

- tag string == VERSION content (exact 1:1 match)
- release notes cite the 1.0.0 CHANGELOG entry

## Evidence

- DONE 2026-12-04 (owner act, GitHub web UI): release "v1.0.0 — Initial release" published; tag `v1.0.0` → commit `81545efd8dfb2f4c591d78c8e512587d0ee4588e` (publish-complete commit; verified via `GET /git/refs/tags` / list_tags). Acceptance met: tag string == `v` + VERSION content `1.0.0` (VCS-05); release notes cite the 1.0.0 CHANGELOG entry verbatim (DOC-06).
- Prior state: BLOCKED-EXTERNAL 2026-12-04 — the agent's GitHub MCP surface exposes no tag/release creation; no workaround attempted (SEC precedence, same discipline as TASK-P06-003).
- Tag naming: `v` + VERSION content, per core/META_RULES.md (tags vX.Y.Z)
