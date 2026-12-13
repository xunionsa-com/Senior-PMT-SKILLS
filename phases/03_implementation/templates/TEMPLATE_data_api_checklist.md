> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Data, Transactions and API Checklist — <feature or release>

Covers IMP-06 (migrations) and IMP-07 (API versioning). Attach to the phase 03 evidence.

## 1. Migrations (IMP-06)
- [ ] Every schema change ships as a versioned `up` script and a `down` script
- [ ] Rollback was rehearsed on a copy of the data; evidence attached
- [ ] Destructive changes: backup confirmed and an expand/contract plan written
- [ ] Destructive changes were raised as a human decision (`core/templates/TEMPLATE_clarification_question.md`)

## 2. Transactions
- [ ] Every multi-write operation is atomic; failure rolls back completely
- [ ] Each transaction appears in the phase data flow diagram and state machine

## 3. API discipline (IMP-07)
- [ ] APIs are versioned (for example `/v1/...`); a breaking change creates a new version
- [ ] Deprecations are announced in `CHANGELOG.md`
- [ ] The contract is documented (OpenAPI or GraphQL schema)
- [ ] Contract tests run in the integration suite
