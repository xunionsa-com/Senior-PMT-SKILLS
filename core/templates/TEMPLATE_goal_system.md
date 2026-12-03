> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# YAML frontmatter (restricted subset: scalars, [inline lists], true/false, null).
# Keep IDs stable forever; retired IDs are never reused (META_RULES #5).
---
id: GOAL-SYS-<slug>
name: <slug>
level: system
parent: null
phase: 00_goal_definition
status: DRAFT
classification: CRITICAL
depends_on: []
skills: []
gates: [GEN-01, GEN-03]
estimate: "<n sessions>"
actual: null
owner: "ai:orchestrator"
methodology_version: "1.0.0"
touches_pii: false
requires_human_act: false
branch: feat/goal-sys-<slug>
---

## Objective

<measurable business outcome — what is true when this system exists>

## Context

<constraints, budgets, regimes, links>

## Scope

**In scope:**
- <…>

**Out of scope:**
- <…>

## Inputs

- <artifacts this graph consumes>

## Deliverables

- <what exists at DONE>

## Acceptance

- <falsifiable, metric-bearing: numbers, thresholds, counts>

## Evidence

- <raw outputs attached at VERIFYING>
