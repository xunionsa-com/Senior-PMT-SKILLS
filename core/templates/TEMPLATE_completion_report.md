> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Completion Report — <task or goal id>

Attach to every commit and phase close (DOD-10, COM-03, AUD-04). Every gate row needs a
command or artifact that proves it. A gate with no proof is not PASS.

## Gate table

| Gate | Requirement | Default threshold (see adapter budgets) | Proof (command / artifact) | Result |
|---|---|---|---|---|
| G1 Build | Compile/build succeeds | 0 errors | `<command>` → `<output>` | PASS / FAIL |
| G2 Lint | Static analysis clean | 0 errors, 0 unjustified warnings | `<command>` → `<output>` | PASS / FAIL |
| G3 Tests | Suites pass | 100% pass, 0 silent skips | `<N> tests, <F> failures` | PASS / FAIL |
| G4 Coverage | Code covered | ≥ 80% overall; 100% critical paths | `<X>% overall, <Y>% critical` | PASS / FAIL |
| G5 Dead elements | No dead UI, routes, transactions | 0 (automated scan) | `<scan report>` | PASS / FAIL |
| G6 Security | Audit and scans clean | 0 CRITICAL/HIGH; 0 secrets | `<scanner output>` | PASS / FAIL |
| G7 Performance | Budgets met | Adapter section "Performance budgets" | `<benchmark numbers>` | PASS / FAIL |
| G8 Docs | Phase artifacts exist, linked, current | DOC-02 checklist complete | `<validator output>` | PASS / FAIL |
| G9 Git | Committed, pushed, CI green | Conventional commit | `<hash>`, CI run `<id>` | PASS / FAIL |

## Status

Exactly one of:

- `DONE`: every gate row is PASS with proof attached.
- `INCOMPLETE (gate: <G#>)`: at least one gate failed. Name the failing gate.
- `BLOCKED (reason: <text>; evidence: <link or output>; unblocks: <what is needed>)`.
- `READY-FOR-REVIEW`: all gates PASS, awaiting human review. Not DONE until merged.

Never write "should be working". Report the gate table as it is.
