> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# YAML frontmatter (restricted subset: scalars, [inline lists], true/false, null).
# Keep IDs stable forever; retired IDs are never reused (META_RULES #5).
---
id: TASK-P<NN>-<seq>-<slug>
name: <slug>
level: task
parent: GOAL-P<NN>-<slug>
phase: <NN>_<slug_underscored>
status: DRAFT
classification: HIGH
depends_on: []
skills: []
gates: [<cited rule IDs>]
estimate: "1 session"
actual: null
owner: "ai:implementer"
methodology_version: "1.0.0"
touches_pii: false
requires_human_act: false
branch: feat/<task-id-lowercase>
---

## Objective

<one session of work, measurably done>

## Context

<inherited constraints; write-set vs core/OWNERSHIP.md>

## Scope

**In scope:**
- <…>

**Out of scope:**
- <…>

## Inputs

- <artifact paths from dependencies>

## Deliverables

- <artifact paths produced>

## Acceptance

- <falsifiable gates with numbers>

## Evidence

- <raw command outputs>
