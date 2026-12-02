> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# HUMAN_ACTS — Acts Never Delegated to an AI

A goal requiring any act below sets `requires_human_act: true` and auto-blocks at that step with escalation (stakeholder-communication-reporter). Extend this registry per project in its RULES_HINTS.md.

| # | Act | Why |
|---|-----|-----|
| 1 | Production credentials / secret provisioning | Irreversible access scope (SEC-01) |
| 2 | Legal sign-off / contracts / regulatory filings | Legal accountability |
| 3 | Money movement / payment configuration changes | Financial irreversibility |
| 4 | Publishing to public registries (app stores, package registries, marketplaces) | Public, hard to retract |
| 5 | Destructive production operations (drops, mass deletes, prod data mutation) | Irreversibility (SEC-09) |
