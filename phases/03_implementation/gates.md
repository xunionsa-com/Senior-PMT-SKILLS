> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Phase 03 — implementation: exit gates

RACI: R = executing agent · A = phase goal owner · C = colocated skills · I = stakeholders (AUD-04 report).

A phase closes only when every gate is evidenced (raw output attached, GEN-04) and CRITICAL/HIGH classifications get a human go/no-go.

## Cited rule gates

- [ ] Every UI element wired to a real backend (IMP-01); mocks only in tests.
- [ ] Every DB change ships migration + rollback (IMP-06).
- [ ] Permissions design documented per feature (IMP-03).
- [ ] No alert/confirm/prompt calls (IMP-04).
- [ ] Gates cited: IMP-01..08, SEC-01, VCS-01, VCS-03.

## Phase-local gates

- [ ] P03-G1: parallel fan-out only after ownership intersection check; collisions serialize.

## Close protocol

1. Audit per AUD-01/02; zero CRITICAL/HIGH findings open.
2. Retro written to docs/goals/retros/ (PHASE_MODEL §12).
3. REGISTRY.md updated; transition recorded with its AUTO_ACTIVATION entries (validator #14).
