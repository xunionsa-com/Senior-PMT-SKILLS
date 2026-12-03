> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Phase 05 — security defense: exit gates

RACI: R = executing agent · A = phase goal owner · C = colocated skills · I = stakeholders (AUD-04 report).

A phase closes only when every gate is evidenced (raw output attached, GEN-04) and CRITICAL/HIGH classifications get a human go/no-go.

## Cited rule gates

- [ ] Threat model finalized: assets, actors, attack surface, mitigations.
- [ ] SAST + DAST + dependency scans: 0 CRITICAL / 0 HIGH open (DOD-06, SEC-06).
- [ ] AuthN/AuthZ enforcement tests for every role × action (SEC-02).
- [ ] Secret scan clean (SEC-01); logs redaction verified (SEC-05, LOG-02).
- [ ] Security headers / CORS / rate limiting verified (SEC-07).
- [ ] Backup restore drill evidence (SEC-09).

## Phase-local gates

- [ ] P05-G1: security sign-off is a named owner decision; CRITICAL classification requires it in writing.

## Close protocol

1. Audit per AUD-01/02; zero CRITICAL/HIGH findings open.
2. Retro written to docs/goals/retros/ (PHASE_MODEL §12).
3. REGISTRY.md updated; transition recorded with its AUTO_ACTIVATION entries (validator #14).
