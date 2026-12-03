> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Phase 06 — release deployment: exit gates

RACI: R = executing agent · A = phase goal owner · C = colocated skills · I = stakeholders (AUD-04 report).

A phase closes only when every gate is evidenced (raw output attached, GEN-04) and CRITICAL/HIGH classifications get a human go/no-go.

## Cited rule gates

- [ ] Environments promote in order with gates between (dev → staging → prod).
- [ ] Rollback / canary / feature-flag plan executed or rehearsed.
- [ ] SBOM + build provenance attached to the release.
- [ ] Release tagged vMAJOR.MINOR.PATCH; CHANGELOG updated (VCS-05, DOC-06).
- [ ] Gates cited: DOD-09, SEC-06, AUD-06.

## Phase-local gates

- [ ] P06-G1: registry publishing (app stores, package registries) is a human act (HUMAN_ACTS #4).

## Close protocol

1. Audit per AUD-01/02; zero CRITICAL/HIGH findings open.
2. Retro written to docs/goals/retros/ (PHASE_MODEL §12).
3. REGISTRY.md updated; transition recorded with its AUTO_ACTIVATION entries (validator #14).
