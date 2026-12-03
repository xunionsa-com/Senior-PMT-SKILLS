> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Phase 04 — testing quality: exit gates

RACI: R = executing agent · A = phase goal owner · C = colocated skills · I = stakeholders (AUD-04 report).

A phase closes only when every gate is evidenced (raw output attached, GEN-04) and CRITICAL/HIGH classifications get a human go/no-go.

## Cited rule gates

- [ ] Unit, component, integration, system, E2E, UAT suites executed.
- [ ] Performance: load, stress, spike, endurance within budgets.
- [ ] Security testing: SAST, DAST, penetration, fuzzing (feeds phase 05).
- [ ] Accessibility, usability, compatibility, localization audits done.
- [ ] Mutation, property-based, contract, snapshot testing where declared.
- [ ] Chaos / failover drill for CRITICAL classification.
- [ ] Regression suite green and blocking (TST-03).
- [ ] Tests 100% pass, coverage ≥80% (100% critical paths) — DOD-03/04.

## Phase-local gates

- [ ] P04-G1: every bug logged with severity + root cause + regression test (TST-05).

## Close protocol

1. Audit per AUD-01/02; zero CRITICAL/HIGH findings open.
2. Retro written to docs/goals/retros/ (PHASE_MODEL §12).
3. REGISTRY.md updated; transition recorded with its AUTO_ACTIVATION entries (validator #14).
