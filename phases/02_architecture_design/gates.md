> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Phase 02 — architecture design: exit gates

RACI: R = executing agent · A = phase goal owner · C = colocated skills · I = stakeholders (AUD-04 report).

A phase closes only when every gate is evidenced (raw output attached, GEN-04) and CRITICAL/HIGH classifications get a human go/no-go.

## Cited rule gates

- [ ] Architecture decision records exist for every significant choice (context, options, decision, consequences).
- [ ] Quality-attribute budgets stated numerically (performance, availability, security).
- [ ] Threat-model seed drafted (feeds phase 05).
- [ ] Gates cited: IMP-07, IMP-08, SEC-02, DOC-03.

## Phase-local gates

- [ ] P02-G1: no undocumented external dependency — each is listed with version, license, and fallback.

## Close protocol

1. Audit per AUD-01/02; zero CRITICAL/HIGH findings open.
2. Retro written to docs/goals/retros/ (PHASE_MODEL §12).
3. REGISTRY.md updated; transition recorded with its AUTO_ACTIVATION entries (validator #14).
