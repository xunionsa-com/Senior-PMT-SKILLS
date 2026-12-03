> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# KIMI_HOST_OPS.md — Kimi host-operations card (D29)

**Verified host convention (D24):** Kimi sessions honor project-level instructions and can read
files on demand. The binding pattern is a **pointer**: project instructions carry a compact
block that says "read and apply this card at session start"; the card itself is the single
source of operational detail (cite-don't-copy, D2). Local copies of this file (host-side caches
such as a `.agent` directory) are **ephemeral** — this repository is canonical; on loss,
regenerate the cache from here, never the reverse.

Scope: operating a project governed by this repository from Kimi (chat projects or CLI).
Governing rules remain [core/RULES.md](../../../core/RULES.md); this card is operational
discipline, not new rules.

## OPS-K1 — Session start protocol

Read the project's resume state first (`session_track.md` or the project's equivalent),
plus any project memory the workspace provides. State **phase / next / blockers** before
acting. Never resume from a guess.

## OPS-K2 — The remote is the persistence guarantee

Treat local storage as a cache. Push early, push small: one commit per logical batch.
Never let more than one session of work exist only locally — storage wipes happen; the
remote is truth.

## OPS-K3 — Fresh reads, no transcription from memory

Before any push, re-read every file from disk. Never emit file content recalled from
earlier tool output. If content must pass through the conversation, print it in bounded
chunks and verify the seams before pushing.

## OPS-K4 — Verify every push

After each commit, compare remote blob SHAs against local git-blob SHA1s, file by file
(GEN-04: claims carry raw output). A truncated or defective push gets an immediate
corrective commit plus re-verification — never a silent retry.

## OPS-K5 — Gates before push

[`validators/validate.py`](../../../validators/validate.py) must be fully green (all checks
+ self-test) before any push, release, or phase close; red means stop. If a file exceeds
the credential's scope (e.g., CI workflow files requiring a `workflow` token scope), the
owner adds it via the host's web UI — **no workarounds** (SEC precedence).

## OPS-K6 — Commit discipline

Conventional commits; never overclaim a diff. VERSION bump + CHANGELOG entry ship in the
SAME commit as the change ([core/META_RULES.md](../../../core/META_RULES.md)); goal-status
flips ship with a regenerated `docs/goals/REGISTRY.md` in the same commit. Protected
branches stay protected.

## OPS-K7 — Scope holds

Human acts stay human ([core/HUMAN_ACTS.md](../../../core/HUMAN_ACTS.md)) — no workarounds
for missing permissions. Attribution only in LICENSE / AUTHORS / NOTICE / file headers (D25).
No secrets in the repo; no forbidden UI literals (alert/confirm/prompt).

## OPS-K8 — State sync + honest reporting

On every state change, update the resume-state file and project memory in the same flow.
Report **Done / Remaining / Next** at milestones, unprompted (AUD-04). Never fake
completion — BLOCKED with raw evidence is a valid status (GEN-03).

## Pointer block (paste into a Kimi project's instructions)

```
HOST RULES: at session start, read and apply adapters/hosts/kimi/KIMI_HOST_OPS.md
(OPS-K1..K8) from this repository. If a local cached copy is missing or stale, regenerate
it from the repository — the repo is canonical, local copies are ephemeral caches. Core:
remote = persistence guarantee; push early/small; read files fresh; verify blob SHAs after
every push; validator fully green before any push; owner adds workflow-scope files via web
UI, no workarounds; GEN-03 — never fake completion, BLOCKED with evidence is valid;
report Done/Remaining/Next (AUD-04).
```
