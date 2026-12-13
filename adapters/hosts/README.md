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

## Hosts covered transitively

Hosts without a repo-convention mechanism (chat-only UIs, IDE plugins with their own config,
Xcode-integrated assistants, etc.) are served by `exports/` paste-bundles — same content,
single file, no installation.

**Cursor, GitHub Copilot, and Windsurf** get no shim (D24). Status after re-checking the official
documentation on 2026-12-13 (D42):

| Host | Native file | Reads AGENTS.md? | Source checked |
|---|---|---|---|
| GitHub Copilot | `.github/copilot-instructions.md` (repository-wide); `.github/instructions/**/*.instructions.md` (path-specific) | Yes, on some surfaces only: VS Code Chat, cloud agent, code review, Copilot CLI. GitHub.com Copilot Chat is not listed. Precedence depends on the client. | [add repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions); [support reference](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| Cursor | `.cursor/rules` (from an earlier search result; not re-verified) | **Unverified.** The docs URL redirects to another product's domain, and no page was read. | [cursor.com/docs/rules](https://cursor.com/docs/rules) (redirects) |
| Windsurf | `.windsurf/rules` and `global_rules.md`; each rules file is limited to 12,000 characters | **Not documented.** The official docs (docs.devin.ai, adopted as Windsurf's source by owner decision, 2026-12-13) do not mention AGENTS.md. Not relied on. | [memories and rules](https://docs.devin.ai/windsurf/plugins/cascade/memories) |

**Correction:** an earlier version of this note said all three read the root `AGENTS.md`. That was wrong for
Cursor and Windsurf, and only partly right for Copilot. Cursor is still unverified (its docs redirect to another domain). Windsurf's
documentation does not mention `AGENTS.md`, so do not rely on it for Windsurf.

## Contributing an adapter

1. Verify the host's convention against its official docs (cite the doc in your PR).
2. Add `adapters/hosts/<host>/README.md`: where the host looks, what file name, what to put there
   (keep it a thin pointer to `ENTRY.md` — no content duplication, cite-don't-copy).
3. Validator green + owner review required (DOC-05: docs in the same commit).
