> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# <Artifact name> — <feature or system>

Use this structure for every specification-type artifact (the canonical list is in
`core/templates/TEMPLATE_phase_artifact_index.md`, items 3–13). Diagrams go inline as Mermaid.

## 1. Purpose
<What this artifact specifies and why it exists.>

## 2. Scope
- In scope: <…>
- Out of scope: <…>

## 3. Actors and roles
| Actor / role | Permissions (link to permissions matrix) | Notes |
|---|---|---|

## 4. Preconditions
- <state or data that must hold before the flow starts>

## 5. Main flow
1. <actor> → <action> → <system response>

## 6. Alternate flows
- A1: <condition> → <flow>

## 7. Exception flows
- E1: <failure> → <handling, user-visible message, retry policy, logging per LOG-01>

## 8. Postconditions
- <state guaranteed after success, and after each failure>

## 9. Data entities touched
| Entity | Fields (type, constraints) | Read / write | Transaction boundary |
|---|---|---|---|

## 10. Invariants
- <rule that must always hold, e.g. "balance never negative">

## 11. Open questions
Use the format in `core/templates/TEMPLATE_clarification_question.md` (COM-01).
- Q1: <…>
