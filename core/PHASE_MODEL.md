# PHASE MODEL — Goal State Machine & Lifecycle Taxonomy

> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

This is the executable model of the repo: how a goal enters, decomposes, flows through phases, and completes — with evidence at every gate.

## 1. The goal hierarchy (fixed, three levels)

```
L0  SYSTEM GOAL  — GOAL-SYS-<slug>          detailed spec of the whole system; holds the phase plan
└── L1  PHASE GOALS — GOAL-P<NN>-<slug>     one per lifecycle phase; complete one-prompt specification
    └── L2  TASK GOALS — TASK-P<NN>-<seq>-<slug>  sub-goals decomposing the phase goal
```

- **Decomposition discipline:** a task goal must be completable within one agent session / context window. Anything larger splits into sibling task goals.
- A goal node is a **prompt package**, not a description: executing a goal means reading the file, never hand-writing a prompt.

## 2. Goal node anatomy

Every goal file is Markdown with YAML frontmatter (metadata) + body (prompt):

```yaml
---
id: TASK-P04-007
name: mutation-testing-suite
level: task                    # system | phase | task
parent: GOAL-P04               # traceability UP — never optional
phase: 04_testing_quality
status: PENDING                # see state machine below
classification: HIGH           # CRITICAL|HIGH|MEDIUM|LOW — inherited unless escalated
depends_on: [TASK-P04-003]     # horizontal edges — enable automation
skills: [SKILL-04, SKILL-12]   # explicit domain skills (layer 4)
gates: [TST-02, DOD-03, DOD-04]  # cited rule IDs — never copied text
estimate: "1 session"
actual: null                   # filled at completion: sessions/tokens/wall-time
owner: "ai:implementer"        # or human:<name> — see RACI in phase gates
methodology_version: "1.0.0"
touches_pii: false             # true → DPIA gate before phase 03
requires_human_act: false      # true → auto-block at the human step (core/HUMAN_ACTS.md)
branch: feat/task-p04-007-mutation-testing-suite
---
```

Body sections, in order: **Objective** (measurable done) · **Context** (inherited constraints) · **Scope** (in/out) · **Inputs** (artifact paths from dependencies) · **Deliverables** (artifact paths produced) · **Acceptance** (gates + verification methods) · **Evidence** (raw outputs to attach).

Templates: `core/templates/TEMPLATE_goal_system.md`, `TEMPLATE_goal_phase.md`, `TEMPLATE_goal_task.md`.

## 3. Status state machine

```
DRAFT → CHARTERED → PENDING → READY → IN_PROGRESS → VERIFYING → DONE
                       │           │          │
                       │           │          └→ FAILED (max 2 retries w/ documented approach change → human)
                       │           └→ BLOCKED (internal reason + evidence)
                       └→ BLOCKED-EXTERNAL (vendor/3rd-party; logged in EXTERNAL_DEPS.md)
Any state → RETIRED (with sunset record; ID never reused)
```

- A goal becomes **READY** exactly when: all `depends_on` are DONE **and** the Definition of Ready lint passes (§5).
- **VERIFYING** = implementation complete, gates/evidence being checked (PR open, CI running).
- **DONE** = all cited gates evidenced, PR merged, registry updated.

## 4. Relationship graph

| Edge | Meaning | Enforced by |
|------|---------|-------------|
| Decomposition (vertical) | parent gate = all children DONE + own gates evidenced | validator: no orphans |
| Dependency (horizontal) | `depends_on` drives READY transitions | validator: no dangling refs |
| Traceability (upward) | every task → phase goal → system goal | validator: parent chain resolves |

## 5. Definition of Ready (goal lint)

A goal may enter READY only when: acceptance criteria are falsifiable (metric-bearing; vague terms without numbers are rejected), scope in/out non-empty, dependencies resolve, classification set, estimate present. Enforced by `validators/validate.py`.

## 6. Classification scales the gates

| Classification | Gate profile |
|----------------|--------------|
| CRITICAL | All phases mandatory; every DoD numeric; security phase sign-off; 100% critical-path coverage |
| HIGH | All phases; security phase mandatory; standard DoD numerics |
| MEDIUM | Phases may be merged/skipped with written justification in the system goal; security gates never skippable for work touching users, data, or network |
| LOW / spike | Minimal path (00 → build → verify); still: no secrets, no faked completion |

## 7. Execution loop (no manual prompt writing)

```
1. LOAD goal graph from docs/goals/
2. SELECT goals with status READY
3. FAN OUT independent READY goals in parallel (check write-set collisions vs core/OWNERSHIP.md first)
4. Per goal: RENDER prompt (4 binding layers: constitutional → always-on delegates
   → context-derived delegates per core/AUTO_ACTIVATION.md → explicit skills) → EXECUTE
5. VALIDATOR checks gates → DONE or BLOCKED/FAILED with evidence
6. Phase tasks all DONE → phase gates (phases/NN_*/gates.md) → human go/no-go (CRITICAL/HIGH) → transition
7. Report Done / Remaining / Next (AUD-04); intervention only at BLOCKED and phase gates
```

Renderer: `bin/render_goal_prompt.py <goal-file>` assembles the four layers deterministically. Conventions-first: any agent can also walk the graph manually following this document.

## 8. Failure semantics

- **Retry:** max 2 automatic retries per FAILED goal, each with a documented change of approach; third failure escalates to human.
- **Rollback/compensation:** any goal touching state (DB, deployments, external systems) declares its compensation plan in the spec body.
- **Idempotency:** goal execution must be safe to re-run; partial work must not corrupt on retry.

## 9. Parallel execution & ownership

`core/OWNERSHIP.md` maps paths/modules → owning phase/goal. Before parallel fan-out, compare READY goals' write-sets; colliding goals serialize. Parallel execution follows `parallel-multi-agent-implementation-orchestrator` (auto-activated).

## 10. Change management

Goal specs are versioned. Changing a DONE goal forces dependents back to PENDING with a note; the graph gives the blast radius. Log changes per DOC-06.

## 11. The 10 phases

| # | Phase | Purpose | Colocated skills |
|---|-------|---------|------------------|
| 00 | goal_definition | Charter, classification, success metrics | — (core templates) |
| 01 | analysis_requirements | Feasibility, elicitation, traceability, business case | SKILL-14, SKILL-03, project-analysis-planning-orchestrator |
| 02 | architecture_design | System/API/UX design, ADRs, trade-offs | SKILL-07, SKILL-08, SKILL-13 |
| 03 | implementation | Build; parallel execution; real-backend wiring | SKILL-11, parallel-multi-agent-implementation-orchestrator |
| 04 | testing_quality | All 19 test types (see phase gates), QA metrics | SKILL-04, SKILL-05, SKILL-12 |
| 05 | security_defense | Threat model finalized, SAST/DAST/pen-test sign-off, hardening, supply-chain review | artifacts colocated (SKILL-06 in core) |
| 06 | release_deployment | Env promotion, rollout, canary/flags, SBOM + provenance | multi-environment-promotion, experimentation-ab-testing-metrics |
| 07 | operations_observability | Monitoring, SRE, incident response, SecOps, DataOps, cost | operations-observability-orchestrator, security-operations-secops, data-operations-dataops, cost-optimization-finops |
| 08 | maintenance_evolution | Tech debt, patching, compliance audits, data migrations | continuous-evolution-debt-manager, compliance-audit-automation |
| 09 | retirement_decommission | Deprecation, data archival, sunset, post-mortem | — (see docs/design-decisions) |

Phase 04 enumerates test types as sub-gates: unit, component, integration, system, E2E, UAT; performance, load, stress, spike, endurance; SAST, DAST, penetration, fuzzing; accessibility, usability, compatibility, localization; mutation, property-based, contract, snapshot; chaos, failover/DR drill; regression (blocking), smoke.

Each phase folder: `entry.md` (open criteria) · `gates.md` (exit gates: cited rule IDs + phase-local gates + RACI header) · `artifacts/` · `skills/` · `templates/`.

## 12. Measurement & learning

- Goals carry `estimate`/`actual`; velocity per classification calibrates future estimates.
- `docs/goals/METRICS.md`: cycle time, gate-failure rate, BLOCKED rate, rework rate — updated at phase close.
- `docs/goals/retros/PHASE-<NN>-retro.md` per phase close; recurring findings feed rule/template amendments via `core/META_RULES.md`.

## 13. Governance hooks

- `core/HUMAN_ACTS.md` — acts never delegable to an AI; goals requiring them auto-block at that step.
- `core/COMPLIANCE_MATRIX.md` — regulation → control → gate → evidence; authored per regime declared by the system goal.
- `touches_pii: true` → DPIA-style assessment artifact required before phase 03.
- Evidence entries record executor provenance: model+version or human, session ID, timestamp.
