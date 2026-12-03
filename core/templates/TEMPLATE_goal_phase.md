> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# YAML frontmatter (restricted subset: scalars, [inline lists], true/false, null).
# Keep IDs stable forever; retired IDs are never reused (META_RULES #5).
---
id: GOAL-P<NN>-<slug>
name: <slug>
level: phase
parent: GOAL-SYS-<slug>
phase: <NN>_<slug_underscored>
status: DRAFT
classification: HIGH
depends_on: []
skills: [<colocated phase skills>]
gates: [<cited rule IDs>]
estimate: "1 phase"
actual: null
owner: "ai:orchestrator"
methodology_version: "1.0.0"
touches_pii: false
requires_human_act: false
branch: feat/goal-p<NN>-<slug>
---

## Objective

<what this lifecycle phase must achieve — one measurable statement>

## Context

<inherited from the system goal; phase-specific constraints>

## Scope

**In scope:**
- all task goals under this phase

**Out of scope:**
- work belonging to other phases

## Inputs

- phases/<NN>_*/entry.md open criteria

## Deliverables

- phase gates evidenced; REGISTRY.md updated

## Acceptance

- 100% of child task goals DONE or RETIRED/BLOCKED-EXTERNAL with evidence
- every gate in phases/<NN>_*/gates.md checked with raw output
- 0 CRITICAL/HIGH audit findings open (AUD-02)

## Evidence

- <phase gate checklist, session file links>
