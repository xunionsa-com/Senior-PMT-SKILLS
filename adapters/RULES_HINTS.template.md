> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# RULES_HINTS template — copy to your project root as `RULES_HINTS.md`

`core/RULES.md` is framework-agnostic (GEN-06). This adapter binds each rule family to **your**
stack. Delete rows that don't apply; add rows your stack needs. Keep the binding mechanical —
a rule without a verification command is a wish.

## Stack

| Concern | Your binding |
|---|---|
| Language / runtime | <!-- e.g. TypeScript / Node 22 --> |
| Framework | <!-- e.g. React + Hono --> |
| Build | <!-- e.g. `pnpm build` --> |
| Lint / format | <!-- e.g. `pnpm lint`, `pnpm format:check` --> |
| Unit tests | <!-- e.g. `pnpm test` --> |
| E2E tests | <!-- e.g. `pnpm test:e2e` --> |
| Coverage gate | <!-- e.g. ≥80% overall, 100% critical paths (DOD) --> |
| DB migrations | <!-- e.g. `drizzle-kit generate` + rollback file required --> |
| Secret scan | <!-- e.g. `gitleaks detect` --> |
| CI | <!-- e.g. GitHub Actions workflow that must be green to merge --> |

## Family bindings

| Rule family | What it means in this stack |
|---|---|
| GEN | <!-- how you evidence "complete, no placeholders" here --> |
| SES | <!-- session log location, e.g. `docs/sessions/` --> |
| DOC | <!-- docs that must ship in the same commit --> |
| DOD | <!-- your concrete gate commands + thresholds --> |
| IMP | <!-- wiring rules: routes, handlers, DB calls, no dead UI --> |
| SEC | <!-- authz checks, parameterization, secret handling --> |
| TST | <!-- test types you run; map to phases/04_testing_quality sub-gates --> |
| LOG | <!-- logging/monitoring conventions --> |
| UI | <!-- UX states: loading/empty/error/success --> |
| VCS | <!-- branch naming `feat/<goal-id>`, PR gates --> |
| AUD | <!-- audit artifacts and where they live --> |
| COM | <!-- compliance regimes your system declares (see core/COMPLIANCE_MATRIX.md) --> |
| ADP | <!-- host adapter notes, if any --> |

## Performance budgets (DOD-07 defaults)

Defaults restored from the predecessor ADMR `core/01_definition_of_done.md`. A project may
tighten these in its own adapter. It must not loosen them without the user's approval
(see CORE-09 §9.4 in the predecessor).

- API reads: p95 ≤ 500 ms
- API writes: p95 ≤ 800 ms
- Page interactive: ≤ 3 s on throttled 4G
- Time to first byte: ≤ 600 ms
- Frontend bundle: first load ≤ 250 KB gzipped (web) unless justified
