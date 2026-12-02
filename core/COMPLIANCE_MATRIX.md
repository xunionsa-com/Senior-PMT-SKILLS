> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# COMPLIANCE_MATRIX — Regulation → Control → Gate → Evidence

Regime-agnostic by default: each system goal declares its regimes; the matrix is authored from this template per regime. One worked example below.

## Template

| Regulation | Control | Gate / rule ID | Evidence artifact |
|---|---|---|---|
| <regime> <article> | <control statement> | <RULE-ID> | <path to evidence> |

## Worked example (GDPR)

| Regulation | Control | Gate / rule ID | Evidence artifact |
|---|---|---|---|
| GDPR Art. 32 | Encryption in transit and at rest | SEC-08 | config review output in phase 05 artifacts |
| GDPR Art. 32 | Pseudonymization / PII redaction in logs | LOG-02 | redaction tests output |
| GDPR Art. 35 | DPIA before processing PII | phase gate (touches_pii) | docs/goals/…/dpia.md |
| GDPR Art. 17 | Right to erasure → deletion path exists | IMP-01/IMP-06 | deletion flow test + migration rollback |
