> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Design Decisions — ADR Index (D1–D29c) + Launch Settings (L1–L7)

Format per amendment (META_RULES #1): context → options → decision → consequences. This index is the authoritative summary; the full rationale lives in the design spec (`goal-driven-engineering-os-design-spec.md`, DRAFT v4 consolidated 2026-12-04, D1–D29c).

## Decisions

| ID | Decision | Status |
|----|----------|--------|
| D1 | New universal repo replaces the three predecessor repos (senior-implementation-rules, pro-skills, delegate-skills); predecessors archived after transition (L6). | accepted |
| D2 | Three-tier architecture: universal `core/` + phase colocation under `phases/NN_*/`; cite-don't-copy between layers. | accepted |
| D3 | Universal, model-agnostic content; host binding only via adapters/convention files/exports. | accepted |
| D5 | Repository name: **Senior-PMT-SKILLS** (PMT expansion left unconfirmed). | accepted |
| D6 | [removed] plugin `senior-dev-stack` rebuilt from this repo as v2.0.0 — final step, requires a separate explicit go. | accepted — HOLD |
| D7 | Build freeze governed content changes during spec finalization (lifted 2026-12-03). | accepted — lifted |
| D8–D12 | Goal model: 3-level graph (system → phase → task), prompt-package goals, classification-scaled gates, failure semantics (max 2 retries then human), dogfooding — this repo's own graph is the worked example. | accepted |
| D13–D17 | Goal ↔ branch ↔ PR traceability; ownership/write-set collision detection before parallel fan-out; estimation with actuals; self-metrics + retros; methodology versioning with re-lint of changed gates. | accepted |
| D18–D19 | Implicit activation: 4-layer binding (constitutional → always-on delegates → context trigger map → explicit skills), no opt-out, validator-enforced; executor provenance recorded in evidence. | accepted |
| D20 | The agent creates and pushes the repo via the owner's GitHub account (xunionsa-com) after showing content. | accepted |
| D21 | Public repo, GPL-3.0 license. | accepted |
| D22 | Compliance dimension: `core/COMPLIANCE_MATRIX.md`, DPIA gate on `touches_pii`, evidence provenance. | accepted |
| D23 | Generalized for public use: no owner-specific markers in normative content, no assumed environment; enforced by the validator generalization lint. | accepted |
| D24 | All-AI-model distribution as an honest 3-tier matrix: native convention files (AGENTS.md/CLAUDE.md/GEMINI.md), verified shims (`adapters/hosts/`), paste-bundle exports (`exports/`), plus the [removed] plugin (D6). Hosts without conventions are covered transitively or by exports — never by invented integrations. | accepted |
| D25 | Ownership block: Eng. Salah Alssayani, Taizz University — Alsaeed Faculty of Engineering & IT, Yemen. GPL-3.0. Attribution only in LICENSE / AUTHORS / NOTICE / file headers. | accepted |
| D26 | The *Senior-PMT-SKILLS* [removed] project is the permanent working studio; the GitHub repo is the canonical public store; the canonical local path `/mnt/agents/output/Senior-PMT-SKILLS/` never moves. **Incident amendment (2026-12-03):** after the sandbox wipe, GitHub is the persistence guarantee — push early, push small; local state is a cache. | accepted |
| D27 | Versioning workstream: every change ships per `core/META_RULES.md` (VERSION bump + CHANGELOG entry in the same commit); releases tagged vMAJOR.MINOR.PATCH (VCS-05). Roadmap: v1.0.0 (initial publish) → v1.1.0 (post-publish hardening + deferred workflow file) → v2.0.0 ([removed] plugin, D6) → further per need. | accepted |
| D28 | All future work happens in sessions inside the [removed] project; every session starts by reading project memory + `session_track.md` and continues the current phase. | accepted |
| D29 | [removed] host-ops adapter: a generalized [removed] host-operations card lands at `adapters/hosts/[removed]/[removed]_HOST_OPS.md` after the `v1.0.0` tag exists (own commit, so the tag stays a pure 1.0.0 tree). Paste-ready export outside the repo (`[removed]-host-ops-rules.md`); if wiped, regenerate from this record. | accepted — gated on v1.0.0 tag |
| D29b | `.agent` rebuild strategy: skip the legacy three-repo rebuild (upstream gaps; predecessors slated for archival per D1/L6); post-v1.0.0, recreate `/home/[removed]/.agent` by cloning this repo incl. the host-ops adapter. `/home/[removed]` is non-persistent — GitHub is canonical; until then the `senior-dev-stack` plugin v1.0.0 is the durable carrier. | accepted |
| D29c | Pointer pattern: host-ops rules seeded as an ephemeral cache at `/home/[removed]/.agent/hosts/[removed]/[removed]_HOST_OPS.md` (OPS-K1..K8 + compact fallback); project instructions reference them via a ~591-char pointer (read-and-apply at session start; wipe fallback = this record / GitHub). | accepted — validated by re-wipe 2026-12-04 |
| D30 | Restore predecessor processes lost in the consolidation: budget defaults (DOD-07), completion report (DOD-10), clarification format (COM-01), spec, behavioral-model, NFR/QA, and architecture-delta templates, canonical 16-artifact index, security baseline, data/API checklist, and a skill index in REGISTRY. **Open, owner decisions, not merged:** (a) license: predecessor content is MIT, repo headers say GPL-3.0; (b) personal data and byline in predecessor files; (c) two activation routers (state-based phase detection in master-entry-orchestrator vs the event trigger map) and the profile matrix; (d) feedback-loop and replan triggers are not mapped; (e) standards currency (WCAG 2.1 to 2.2, ISO 25010 edition, OWASP Top 10 edition), unverified here; (f) installer, CONTRIBUTING, and issue templates; (g) IDE shims for Cursor, Copilot, Windsurf: D24 forbids unverified shims. | accepted — partial; open items listed |
| D31 | Relicense the repository from GPL-3.0 to MIT, starting with version 2.0.0. Supersedes the license decision in D21 and the license wording in D25. The MIT-licensed predecessor content (pro-skills, delegate-skills) now matches the repo license; ADMR content relicensed by its copyright holder, who chose this option. Releases 1.0.0 through 1.2.0 stay GPL-3.0 and are not changed. **Verify before publishing:** confirm no other contributor holds copyright in the ADMR content. | accepted |
| D32 | Update standard editions. WCAG 2.1 → WCAG 2.2 (UI-02 text and skill references): W3C Recommendation, 5 Oct 2023, latest published edition 2024. ISO 25010 → ISO/IEC 25010:2023 (Edition 2, Nov 2023). OWASP Top 10 → OWASP Top 10:2025 (named in pro-skills-master-orchestrator). Verified by web search on 2026-12-13; re-verify at each release. **Open follow-up:** TST-04 and the restored NFR/QA template list the quality attributes of the older model; align them to the nine characteristics of ISO/IEC 25010:2023 in a separate amendment. | accepted |
| D33 | Align quality attributes to the nine characteristics of ISO/IEC 25010:2023. Amends TST-04 (rule text, per META_RULES #1) and updates the restored NFR/QA template, project-analysis §3.6, SKILL-05 §3.1, and the SKILL-14 requirement tree. Renames usability → interaction capability and portability → flexibility; adds functional suitability, compatibility, and safety where missing. Closes the follow-up in D32. **Verify:** the nine top-level names are confirmed by several secondary sources. Sub-characteristic names (for example, user engagement, and the safety sub-features) come from secondary sources and must be checked against the ISO text. | accepted |
| D34 | Installer and contributor scaffolding. `bin/install_methodology.py` is a stdlib-only Python script. It copies core/, phases/, adapters/, ENTRY.md, and VERSION into `<project>/senior-pmt-skills/`, creates RULES_HINTS.md from the adapter template, and creates pointer files only for AGENTS.md, CLAUDE.md, and GEMINI.md (D24). It never overwrites an existing file, and `--upgrade` replaces only the managed copy. **No npm package:** the predecessor packages (ADMR npm, pro-skills setup.js) are not carried over. Publishing to a registry is a human act (HUMAN_ACTS #4), and D1 archives the predecessors. Predecessor shims for Cursor, Copilot, and Windsurf are not carried over (D24). CONTRIBUTING.md and issue templates are new; the predecessor versions contained personal contact data and were not merged. **Known limit:** the installed copy omits bin/ and validators/, so ENTRY's validator step runs from the Senior-PMT-SKILLS checkout, not from the project. | accepted |
| D35 | Public contact data and byline, decided by the owner. The email address in AUTHORS is kept (owner choice; git history retains earlier commits, and rewriting history is a separate decision). The byline in file headers keeps name, university, and city (D25). The self-description with an experience figure is removed from AUTHORS. No other personal data is published. | accepted |
| D36 | Ownership lists the owner only. At the owner's direction, the AUTHORS entry that named an AI model as co-author is removed, and the owner's name is spelled as chosen in D35 ("Salah Alssayani"). The git history of earlier commits still records the AI co-author trailers; rewriting history is a separate decision. | accepted |

## Launch settings

| ID | Setting |
|----|---------|
| L1 | Attribution header on every file |
| L2 | READMEs in EN + AR |
| L3 | HUMAN_ACTS registry: 5 categories of never-delegated acts |
| L4 | Initial release v1.0.0 |
| L5 | GitHub Actions validator CI (file authored; push deferred — token lacks `workflow` scope, see `docs/goals/EXTERNAL_DEPS.md`) |
| L6 | Archive the 3 old repos after plugin v2.0.0 (human act) |
| L7 | Solo-optimized, team-ready |

## Incident record — 2026-12-03 storage wipe

The local tree was lost at 26/155 files published (last commit `cb57778b`). Recovery (TASK-P06-002): the 26 remote files were re-seeded byte-exact from GitHub; the remaining tree was regenerated from the three source repos plus this decision record (SKILL-01 regeneration verified byte-exact against the surviving remote file). Pre-incident raw session outputs are not recoverable and are not reconstructed as if they existed (GEN-03).

Follow-up (2026-12-04): the out-of-repo host-ops cache (`/home/[removed]/.agent`, D29c) and the paste-ready export (D29) were wiped a second time and regenerated from this decision record — confirming the pointer pattern: canonical content lives in GitHub + project memory, local disk is a cache.
