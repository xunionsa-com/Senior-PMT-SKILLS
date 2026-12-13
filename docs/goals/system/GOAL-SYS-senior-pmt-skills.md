> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

---
id: GOAL-SYS-senior-pmt-skills
name: senior-pmt-skills
level: system
parent: null
phase: 00_goal_definition
status: IN_PROGRESS
classification: CRITICAL
depends_on: []
skills: [pro-skills-master-orchestrator]
gates: [GEN-01, GEN-03]
estimate: multi-session
actual: null
owner: "ai:orchestrator"
methodology_version: 1.0.0
touches_pii: false
requires_human_act: false
branch: feat/goal-sys-senior-pmt-skills
---

## Objective

Build and publish Senior-PMT-SKILLS: one universal, public, MIT-licensed (from 2.0.0; GPL-3.0 before), model-agnostic repository giving any AI host a complete goal-driven engineering methodology — 100% of repo files validator-green and published to xunionsa-com/Senior-PMT-SKILLS.

## Context

Dogfood graph: this repository building itself (D12). Constraints: ENTRY.md prohibitions, precedence SEC > DOD > GEN-03 > IMP > DOC/AUD; generalized public content (D23); attribution only in LICENSE/AUTHORS/NOTICE/headers (D25).

## Scope

**In scope:**
- Consolidation of senior-implementation-rules + pro-skills + delegate-skills into one tree
- Goal engine (3-level graph, prompt renderer, AUTO_ACTIVATION), 10-phase model, 32 skills
- Validation (16 checks + self-test), multi-host distribution (AGENTS/CLAUDE/GEMINI + exports)
- Public GPL-3.0 publish to GitHub with v1.0.0 tag

**Out of scope:**
- [removed] plugin v2.0.0 packaging (P08, separate go per D6)
- Archival of the 3 old repos (P09, human act per L6)
- CI workflow file push (deferred: token lacks workflow scope)

## Inputs

- Design spec DRAFT v4 (goal-driven-engineering-os-design-spec.md)
- Source repos (3) as raw material
- Decision record D1–D28, launch settings L1–L7

## Deliverables

- Complete repo tree (~154 files) at the canonical local path
- Public remote xunionsa-com/Senior-PMT-SKILLS at v1.0.0

## Acceptance

- validators/validate.py = 16/16 PASS and --self-test detects seeded violations
- bin/render_goal_prompt.py --check = 35/35 rendered
- remote == local (spot-hash ≥ 5 files) after final push
- 0 owner-marker leaks outside LICENSE/AUTHORS/NOTICE/headers (generalization lint)

## Evidence

- validator + renderer raw outputs in docs/sessions/
- Raw command outputs were lost in the 2026-12-03 sandbox storage wipe; this entry was reconstructed from the decision record and session summaries. See docs/sessions/2026-12-03-build-session.md and the recovery session file.
