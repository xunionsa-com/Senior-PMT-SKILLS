> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Changelog — Senior-PMT-SKILLS

## 2.9.0 — 2026-12-14

Minor (plugin behaviour; no rule or gate changed):
- The plugin applies its entry rules automatically: `hooks/hooks.json` runs a SessionStart hook (`hooks/session_start.py`, stdlib only) on startup, resume, clear and compact. The hook prints the entry skill as session context, capped at 9,500 characters.
- `bin/plugin_session_start.py` is the source; `bin/build_plugin.py` copies it into the plugin.
- Not verified: SessionStart wrapper text as seen by the model; `python3` on every Windows install (the hook fails open, printing an error to stderr, and does not block the session).

## 2.8.0 — 2026-12-14

Minor (distribution; no rule or gate changed):
- The repository is a Claude plugin marketplace: `.claude-plugin/marketplace.json` lists `senior-pmt-skills` (source `./plugins/senior-pmt-skills`), installable with `claude plugin marketplace add xunionsa-com/Senior-PMT-SKILLS` and `claude plugin install senior-pmt-skills@senior-pmt`.
- The built plugin is committed at `plugins/senior-pmt-skills/`. 2.7.0 built it under `dist/`, which is git-ignored and not installable from the repository.
- `bin/build_plugin.py --check` fails when the committed plugin differs from a fresh build. CI wiring is not added: the workflow file needs the `workflow` token scope (see `.github/workflows/validate.yml`).
- Plugin manifest gains an `author` field.
- Not verified: claude.ai upload of the zip; Codex plugin format; public directory listing (not done).

## 2.7.0 — 2026-12-13

Minor (new distribution artifact; no rule or gate changed):
- `bin/build_plugin.py` builds a Claude plugin from the repository sources into `dist/senior-pmt-skills/` (manifest `.claude-plugin/plugin.json`, one folder per skill, and an entry skill from `ENTRY.md`). Optional `--zip`. Stdlib only (D44).
- Built skill names are lowercased (`SKILL-06` → `skill-06`) because the claude.ai skill rules require lowercase names and folder == name. The repository keeps its names.
- `dist/` is git-ignored; the build is reproducible from source.

## 2.6.0 — 2026-12-13

Minor (two new validator checks; validator CLI hardened; no rule ID added or removed):
- Fixed: `validators/validate.py` reported 17/17 PASS for a stray positional argument or a missing `--root` (it silently validated itself). Arguments are now parsed strictly; unknown arguments and a non-directory `--root` exit non-zero.
- Added: check #18 secret scan (high-confidence token shapes) and check #19 stdlib-only imports. SECURITY.md and RULES_HINTS.md cited a secret scan as #16 that did not exist; they now cite the real checks (#13, #18, #19).
- Added: self-test seeds a committed secret and a non-stdlib import, and asserts the two CLI misuse cases fail (12 seeded classes, including a PGP private key block and a token disguised by a comment, + 2 CLI cases).
- Changed: `bin/render_goal_prompt.py --root <project>` renders a project's own `docs/goals/`; the installer now copies the renderer into `<target>/senior-pmt-skills/bin/`. ENTRY.md step 6 no longer tells projects to run the repository validator.
- Fixed: README.ar.md header said GPL-3.0; the license is MIT (the footer already said so).

## 2.5.0 — 2026-12-13

Minor (one rule added):
- GEN-09 (HIGH) added: every command or process runs with an explicit timeout; a timed-out command is halted, its root cause repaired or the timeout raised with written justification, and it is never retried blindly (D43). Source: ADMR 2.1.0 local edition of 2026-10-20 (`.opencode/senior-rules`), the only copy that held this rule.

## 2.4.3 — 2026-12-13

Patch (verification record only):
- Windsurf source adopted by owner decision: docs.devin.ai (docs.windsurf.com redirects there). Its page does not mention AGENTS.md, so the adapter note no longer relies on it for Windsurf (`adapters/hosts/README.md`, D42).
- Cursor remains unverified.

## 2.4.2 — 2026-12-13

Patch (verification record only):
- D42 updated: WCAG 2.2 Level AA wording confirmed verbatim from the W3C Understanding page. Cursor and Windsurf remain unverified: their documentation URLs redirect to other domains.

## 2.4.1 — 2026-12-13

Patch (corrections from re-verification; no rule or gate changed):
- Host note corrected: Cursor and Windsurf are not confirmed to read AGENTS.md (earlier claim withdrawn); Copilot reads AGENTS.md on some surfaces only (`adapters/hosts/README.md`, D42).
- WCAG current Recommendation recorded as 12 December 2024 (D42). Level AA wording not yet read verbatim.
- OWASP Top 10:2025 category names confirmed against the official page (D42).

## 2.4.0 — 2026-12-13

Minor (content removal, verification method, and one verified rename):
- Removed artifacts tied to a single AI host: the host-specific adapter, its goal (GOAL-P08), and their index and ledger rows (D39). Git history is not rewritten.
- Authorship recorded: the owner is the sole author; the AI tool used is not named as an owner (D39).
- Standards verification method added: `docs/verification/STANDARDS_VERIFICATION.md` (D40).
- SKILL-05: Reliability's "Maturity" renamed "Faultlessness" per the 2023 edition (D41). Replaceability kept and flagged, because one source differs.

## 2.3.0 — 2026-12-13

Minor (new validator check; no rule ID or gate changed):
- Validator check 17: every skill named in the activation trigger map (`core/AUTO_ACTIVATION.md`) must exist. Self-test gains a seeded violation (8 classes). ADR D37 records the single-router decision.
- Check counts updated in CONTRIBUTING, GEMINI, README, and RULES_HINTS.
- Host adapters: Cursor, GitHub Copilot, and Windsurf read the root AGENTS.md, so no separate shims are added (see `adapters/hosts/README.md`; D24).
- SKILL-05 quality model aligned to ISO/IEC 25010:2023 sub-characteristics (ADR D38). Partial verification is recorded in D38.

## 2.2.2 — 2026-12-13

Patch (attribution text only):
- AUTHORS: ownership lists the owner only. The AI co-authorship line is removed, and the owner's name uses the spelling chosen in D35.
- ADR D36 records the change.

## 2.2.1 — 2026-12-13

Patch (attribution text only; no rule, gate, or behavior change):
- AUTHORS: removed the self-description with an experience figure. Name, affiliation, and contact line are unchanged.
- ADR D35 records the owner's decisions on public contact data and the byline.

## 2.2.0 — 2026-12-13

Minor (new tooling and contributor documents; no rule ID or gate changed):
- `bin/install_methodology.py`: stdlib-only installer. Copies the methodology into a project and creates pointer files only for verified host conventions (D24). Never overwrites; `--upgrade` replaces only the managed copy. Tested in a temporary project: dry-run, install, refusal on re-run, upgrade preserves the project's RULES_HINTS.md.
- `CONTRIBUTING.md`: workflow, branch and commit rules, the three checks that must pass, scope rules, licensing of contributions.
- `.github/ISSUE_TEMPLATE/`: bug report and feature request (generic; no personal data).
- README (EN and AR): installer usage in step 1.
- ADR D34 records the decision: no npm package (publishing is a human act), predecessor shims not carried over, known limit of the installed copy.

## 2.1.0 — 2026-12-13

Minor (standard editions updated; rule UI-02 text changes its reference; no rule ID added or removed):
- WCAG 2.1 → WCAG 2.2 in UI-02 and in the accessibility sections of skills SKILL-04, SKILL-13, SKILL-14, and project-analysis-planning-orchestrator, plus the checklist in pro-skills-master-orchestrator.
- ISO 25010 → ISO/IEC 25010:2023 in project-analysis-planning-orchestrator and SKILL-05.
- OWASP Top 10 → OWASP Top 10:2025 in pro-skills-master-orchestrator.
- Quality attributes aligned to the nine characteristics of ISO/IEC 25010:2023 (ADR D33): TST-04 rule text, NFR/QA template, project-analysis §3.6, SKILL-05 §3.1, SKILL-14 tree.
- Verified by web search on 2026-12-13 (W3C, ISO, OWASP pages). ADR D32 records the change and an open follow-up on quality attributes.

## 2.0.0 — 2026-12-13

Major (license change; no rule ID or gate changed):
- Repository relicensed from GPL-3.0 to MIT (decision D31). Updates LICENSE, NOTICE, README (EN and AR), AUTHORS, and the license line in every file header.
- Releases 1.0.0 through 1.2.0 remain GPL-3.0 and are not changed.
- NOTICE rewritten as a lineage record. The source MIT LICENSE files spell the holder "Allsayani"; this repository uses "Alssayani" per the owner's choice. Review before publishing.

## 1.2.0 — 2026-12-13

Minor (new templates and restored procedures; no rule IDs added or removed):
- Restores the DOD-07 performance budget defaults to `adapters/RULES_HINTS.template.md` and `RULES_HINTS.md`.
- New templates: `core/templates/TEMPLATE_completion_report.md` (gate table G1–G9, status vocabulary),
  `core/templates/TEMPLATE_clarification_question.md` (COM-01 format), `core/templates/TEMPLATE_phase_artifact_index.md`
  (canonical 16 artifacts), `phases/02_architecture_design/templates/` (spec artifact, behavioral models, architecture delta),
  `phases/01_analysis_requirements/templates/TEMPLATE_nfr_qa.md`, `phases/05_security_defense/templates/TEMPLATE_security_baseline.md`,
  `phases/03_implementation/templates/TEMPLATE_data_api_checklist.md`.
- Adds a generated skill index to `docs/goals/REGISTRY.md` (ENTRY §9 pointed there but it was empty).
- Corrects the overstated validator-14 claim in `core/AUTO_ACTIVATION.md`.
- ADR D30 records the restore and lists open owner decisions (license, byline, activation routers, standards currency, installer, IDE shims).

## 1.1.1 — 2026-12-13

Patch (validator fixes, no rule or gate changes):
- Generalization lint (check 10) accepts the canonical hyphenated author form
  `Eng. Salah-Alssayani` in the attribution header. Commit 1ab6613 had turned CI red on `main`.
- Rule-ID grammar accepts 2-letter families. The `UI` family (UI-01..UI-04) was silently
  dropped by the catalog parser in `validators/validate.py` and `bin/render_goal_prompt.py`;
  the catalog now parses as 77 rules across 13 families (was 73 across 12).
- Verified: validator 16/16 PASS, self-test 7/7 seeded violations caught, renderer 35/35 OK.
- Open (owner decision): the spelling of the author name is still mixed across headers
  (`Salah Alssayani` in most files, `Salah-Alssayani` in README, AUTHORS, NOTICE).

## 1.1.0 — 2026-12-04

Minor (first post-release increment on the v1.1.0 hardening track):
- TASK-P06-004 DONE: owner published release v1.0.0, tag → 81545efd (VCS-05, DOC-06).
- Remaining on this track: CI workflow file via owner web UI (TASK-P06-003), then
  P07 adoption-feedback opens per its entry criteria.

## 1.0.1 — 2026-12-04

Patch (decision-record clarification, no rule or gate changes):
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
