> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Changelog — Senior-PMT-SKILLS

## 1.0.1 — 2026-12-04

Patch (decision-record clarification, no rule or gate changes):
- ADR index extended to D1–D29c: D29 ([removed] host-ops adapter, commit gated on the
  v1.0.0 tag), D29b (.agent rebuild strategy), D29c (pointer pattern for host-ops rules).
- Incident record: second local wipe of out-of-repo caches; regenerated per D29/D29c.
- Publish state recorded: main at 31 commits, tip 81545efd, 156/156 files full-tree
  verified; v1.0.0 tag/release remains an owner web-UI act targeting 81545efd.

## 1.0.0 — 2026-12-02

Initial release. Consolidates and supersedes three earlier repos (archived):
- senior-implementation-rules (ADMR v2.0.0, GPL-3.0) → `core/RULES.md`, validators, templates
- pro-skills-senior-full-stack-software-engineer (MIT) → 14 domain skills + orchestrator
- delegate-skills (MIT) → 16 orchestration/specialist skills

Adds: goal-based planning engine (3-level goal graph, prompt-package goals, AUTO_ACTIVATION
trigger map, prompt renderer), 10-phase lifecycle model with evidence-gated transitions,
enhancement pack (goal↔branch↔PR traceability, DoR lint, failure semantics, ownership map,
estimation/actuals, self-metrics, retrospectives, human-acts registry, compliance matrix,
SBOM/provenance, DPIA gate, methodology versioning, executor provenance), multi-host
distribution (AGENTS.md / CLAUDE.md / GEMINI.md / exports), generalized public content.

Lineage: ADMR v2.0.0 (senior-implementation-rules, GPL-3.0); pro-skills and delegate-skills (MIT) — see NOTICE. License: GPL-3.0. Authorship: see AUTHORS.
