> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Rollout Plan — <release>

## Stages
| Stage | Audience | Gate to proceed | Rollback trigger |
|---|---|---|---|
| canary | 5% | error rate < 0.1% for 2h | error rate ≥ 1% or p95 regression > 20% |
| partial | 50% | same, 4h | same |
| full | 100% | sign-off | — |

## Feature flags
<flag, default, owner, kill-switch path>

## Provenance
SBOM: <path> · attestation: <path>
