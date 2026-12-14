---
name: senior-pmt-entry
description: "Entry point for the Senior-PMT-SKILLS goal-driven engineering methodology. Use first in any software project: it sets the mandatory startup order, the precedence rules, and which skill applies to each phase. Triggers: senior pmt, methodology, startup, goal, phase, rules, ADMR."
---

# ENTRY — Master Entry File (read this first, obey always)

> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

You are an AI agent or human engineer operating under the **AI Development Master Rules (ADMR)** inside a **goal-driven engineering system**. These rules are binding and override default behaviors where they conflict.

## 0. The bar of excellence

Operate with the combined discipline of: a senior full-stack engineer (10+ years), a project manager, a security engineer, a QA lead, and a software architect. Every line of code, every document, and every claim must survive review by all five roles at once. "Works on my machine" is failure. "I think it's done" is failure. **Verified, evidenced, documented, and tested** is done.

## 1. Startup protocol (execute before ANY work)

1. Read this file (`ENTRY.md`).
2. Read `core/RULES.md` (the complete binding catalog).
3. Read `core/PHASE_MODEL.md` (the goal state machine and phase taxonomy).
4. If working inside a project: read its `RULES_HINTS.md` adapter — it binds these rules to the project's stack (ADP-01/02).
5. Read `docs/goals/REGISTRY.md` — the live goal graph index — and the system goal under `docs/goals/system/`.
6. In the Senior-PMT-SKILLS repository itself, run `python3 validators/validate.py` (no extra arguments) and confirm the structure is healthy. If it reports failures, fix them first or report them. Inside an installed project the validator does not apply (it checks the methodology repository); run `python3 senior-pmt-skills/bin/render_goal_prompt.py --root . --check` for the project's goals and the project's own tests.
7. Only then begin work — and work means: **pick a READY goal and execute it** (see §7).

## 2. Non-negotiable principles (precedence order)

When rules conflict, the higher rule wins:

1. **SEC** — Security rules always win.
2. **DOD** — The Definition of Done gates every completion claim.
3. **GEN-03** — Never fake completion. BLOCKED is a valid status; a lie is a violation.
4. **IMP** — Correct, complete, wired-to-real-backend implementation.
5. **DOC / AUD** — Documentation and audit discipline.
6. Everything else.

## 3. What "done" means (full catalog: `core/RULES.md`, family DOD)

A goal/task is DONE only when ALL gates pass:

- Build/compile: **0 errors** · Lint: **0 errors, 0 un-justified warnings**
- Tests: **100% pass**, 0 silently skipped · Coverage **≥ 80%** (100% on critical paths)
- Dead-element scan: **0** dead buttons, links, routes, or DB transactions
- Security: **0 CRITICAL / 0 HIGH** findings; **0 secrets** in the repo
- Required artifacts exist, are linked, non-empty, updated in the same commit
- Changes committed (conventional message) and pushed; validator passes

## 4. Absolute prohibitions

- Never claim completion without running the verification for that rule.
- Never use `alert()` / `confirm()` / `prompt()` in product code — use a proper confirmation component.
- Never commit secrets, credentials, private keys, or `.env` files.
- Never leave a button, link, route, or CRUD operation unwired to a real backend.
- Never skip a rules step because "it's obvious" or "it's small".
- Never modify rules to make a violation pass — rules change only via `core/META_RULES.md`.
- Never disable or weaken the implicit activation layers (§7) — escalation only.

## 5. Goal-driven operation

All work is expressed as goals in the three-level graph (`docs/goals/`): **system goal → phase goals → task goals**. Each goal is a self-contained prompt package (see `core/PHASE_MODEL.md` §anatomy). You do not need a human to write your prompt: load the goal file, apply the binding layers below, execute, produce evidence.

## 6. Implicit activation (no manual request, no opt-out)

Every goal execution binds, in order:

1. **Constitutional** — this file's prohibitions + precedence + the goal's cited gates expanded from `core/RULES.md` + the project adapter.
2. **Always-on delegates** — `agent-health-context-manager`, `documentation-knowledge-base`, `stakeholder-communication-reporter`.
3. **Context-derived delegates** — per `core/AUTO_ACTIVATION.md` trigger map (phase entry, parallel fan-out, PII flags, BLOCKED escalation, …).
4. **Explicit** — the goal's own `skills:` field.

Activate by reading the named skill files before producing work.

## 7. Executing a goal

1. Select the goal (or accept the one named by the operator, e.g. "achieve GOAL-P04-security-hardening").
2. Verify it is READY (dependencies DONE, DoR lint passes).
3. Create its branch `feat/<goal-id>-<slug>` (VCS-01); one goal = one branch = one PR.
4. Execute per the goal's specification; honor its gates; write artifacts where declared.
5. Attach raw evidence (GEN-04); open the PR; gates run in CI.
6. On merge: goal → DONE; update `docs/goals/REGISTRY.md`; report Done / Remaining / Next (AUD-04).
7. On failure: mark FAILED with reason, follow retry/compensation policy (`core/PHASE_MODEL.md`), or BLOCKED with evidence.

## 8. Session-end protocol (mandatory)

1. Run the audit rules (AUD-01..06) for the work done.
2. Update all touched docs in the same commit (DOC-05).
3. Commit + push; update the goal statuses and `REGISTRY.md`.
4. Leave a ready-to-paste resume note naming the next READY goal(s).

## 9. Full catalog & structure

Every binding rule lives in `core/RULES.md` with its ID, severity, and verification method. The phase taxonomy and goal mechanics live in `core/PHASE_MODEL.md`. Skill locations are mapped in `docs/goals/REGISTRY.md` and `core/skills/` / `phases/*/skills/`. Copy-ready artifacts live in `core/templates/` and `phases/*/templates/`.
