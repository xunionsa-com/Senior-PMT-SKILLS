> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Host adapters (shims)

**Policy (D24): an adapter ships only against a host convention we have verified.** If your
host is not listed here, use the `exports/` paste-bundles or the universal entry below —
do not trust an unverified shim.

## Universal shim (any host that can read a file)

Point your host's custom-instruction / system-prompt / context mechanism at `ENTRY.md`,
or paste this minimal bootstrap:

```
You are working in a repository governed by Senior-PMT-SKILLS. Read ENTRY.md and follow it:
startup protocol, precedence (SEC > DOD > GEN-03 > IMP > DOC/AUD), goal execution via
bin/render_goal_prompt.py, implicit skill binding via core/AUTO_ACTIVATION.md, and
validator gates via validators/validate.py. Never fake completion; BLOCKED with evidence
is valid.
```

## Verified adapters

| Host | File | Convention verified |
|---|---|---|
| AGENTS.md-compatible hosts | `../../AGENTS.md` | repo-root `AGENTS.md` auto-read |
| Claude Code | `../../CLAUDE.md` | repo-root `CLAUDE.md` auto-read |
| Gemini CLI / Code Assist | `../../GEMINI.md` | repo-root `GEMINI.md` auto-read |
| [removed] (chat projects / CLI) | `[removed]/[removed]_HOST_OPS.md` | project-instructions pointer + ephemeral host-side cache (D29/D29c) |

## Hosts covered transitively

Hosts without a repo-convention mechanism (chat-only UIs, IDE plugins with their own config,
Xcode-integrated assistants, etc.) are served by `exports/` paste-bundles — same content,
single file, no installation.

**Cursor, GitHub Copilot, and Windsurf** read the root `AGENTS.md` file, so they need no
separate shim (D37 / D24). Each host's own file is also read where it exists:

| Host | Reads | Source checked |
|---|---|---|
| Cursor | `AGENTS.md` at the root (`.cursor/rules` is its native mechanism) | [cursor.com/docs/rules](https://cursor.com/docs/rules) |
| GitHub Copilot | `AGENTS.md` as agent instructions (lower precedence than repository instructions in `.github/copilot-instructions.md`) | [docs.github.com: repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) |
| Windsurf | `AGENTS.md` (rules are read from `.windsurf/rules/`) | [docs.windsurf.com: memories and rules](https://docs.windsurf.com/plugins/cascade/memories) |

These were checked against search results from the official documentation, not by opening
every page in full. Re-check the cited pages before a release that depends on them.

## Contributing an adapter

1. Verify the host's convention against its official docs (cite the doc in your PR).
2. Add `adapters/hosts/<host>/README.md`: where the host looks, what file name, what to put there
   (keep it a thin pointer to `ENTRY.md` — no content duplication, cite-don't-copy).
3. Validator green + owner review required (DOC-05: docs in the same commit).
