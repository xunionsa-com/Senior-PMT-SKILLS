> Author: Eng. Salah-Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Senior-PMT-SKILLS

**A goal-driven engineering operating system for AI-assisted development.** One repository
gives any AI coding host — Claude, GPT, Gemini, Zed, or any tool that reads repo
conventions — a complete, enforceable methodology: a system goal decomposes into phase goals,
phase goals into session-sized task goals, and **every goal renders into a complete one-prompt
specification package**. No manual prompt engineering; rules and skills bind implicitly at
every level.

```
GOAL-SYS-<slug>            what the system must achieve (business outcome, metrics, constraints)
  └── GOAL-P<NN>-<slug>    what one lifecycle phase must achieve (10 phases, evidence-gated)
        └── TASK-P<NN>-<seq>-<slug>   one session of work (one branch, one PR, one gate set)
```

## Why

AI coding assistants fail projects the same way juniors do: no definition of done, skipped
phases, fake completion, orphaned docs, untracked risk. Senior-PMT-SKILLS encodes the senior
bar as **machine-checkable structure**:

- **Rules** — a complete catalog (`core/RULES.md`: GEN/SES/DOC/DOD/IMP/SEC/TST/LOG/UI/VCS/AUD/COM/ADP)
  with precedence `SEC > DOD > GEN-03 > IMP > DOC/AUD` and numeric DoD gates.
- **Goals** — every unit of work is a named, citable goal file with frontmatter (status,
  dependencies, gates, owner) and a full specification body (objective → evidence).
- **Skills** — 32 professional/orchestrator skills colocated with the lifecycle phase they serve.
- **Implicit activation** — the right rules and delegates bind automatically at every task,
  goal, and phase (`core/AUTO_ACTIVATION.md`). No opt-out; validator-enforced.
- **Validators** — 19 mechanical checks (`validators/validate.py`) including goal-graph
  integrity, DoR lint, generalization lint, and evidence requirements. Green or it didn't happen.

## The 10 phases

`00 goal_definition → 01 analysis_requirements → 02 architecture_design → 03 implementation →
04 testing_quality → 05 security_defense → 06 release_deployment → 07 operations_observability →
08 maintenance_evolution → 09 retirement_decommission`

Each phase folder carries `entry.md` (entry criteria), `gates.md` (exit gates citing rule IDs),
`artifacts/`, `templates/`, and its colocated `skills/`. Retirement is first-class.

## Quickstart

**1. Adopt the methodology in your project**

Copy (or submodule) this repo into your project — or reference it. Or run the installer, which copies the methodology and creates the host pointer files without overwriting anything:

```bash
python3 bin/install_methodology.py --target <your-project> --dry-run   # preview
python3 bin/install_methodology.py --target <your-project>
```

Then:

```bash
# bind the generic rules to YOUR stack
cp adapters/RULES_HINTS.template.md RULES_HINTS.md   # fill in your commands

# create your first goal
cp core/templates/TEMPLATE_goal_system.md docs/goals/system/GOAL-SYS-<yours>.md
```

**2. Execute a goal without writing a prompt**

```bash
python3 bin/render_goal_prompt.py --goal TASK-P01-001-<your-task>
```

Paste the rendered package into any AI host. It contains the goal spec, the verbatim rules
it cites, the auto-activated skills, and the execution protocol (branch, gates, evidence).

**3. Prove it**

```bash
python3 validators/validate.py            # 19 checks, exit 0 = green
python3 validators/validate.py --self-test
python3 bin/render_goal_prompt.py --check
```

## Install as a Claude plugin

The repository is a Claude plugin marketplace that lists one plugin, `senior-pmt-skills` (the entry skill plus 32 phase skills).

```bash
claude plugin marketplace add xunionsa-com/Senior-PMT-SKILLS
claude plugin install senior-pmt-skills@senior-pmt
claude plugin list
```

Once installed, the plugin applies the entry rules automatically at the start of each session (a SessionStart hook; it needs `python3` on your PATH). To rebuild the plugin after changing the sources, run `python3 bin/build_plugin.py`, then commit `plugins/senior-pmt-skills/`. `python3 bin/build_plugin.py --check` fails if the committed copy is out of date.

## Adoption paths per AI host (D24)

| Tier | What | Hosts |
|---|---|---|
| Native conventions | `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` at this repo's root point the host at `ENTRY.md` | hosts that auto-read repo convention files |
| Shims | `adapters/hosts/<host>/` — thin per-host entry adapters | hosts with custom config locations |
| Exports | `exports/` — single-file paste bundles for chat-only hosts | any chat UI |

## This repo dogfoods itself (D12)

`docs/goals/` contains the live goal graph of **this repository building itself** — 1 system
goal, 10 phase goals, 24 task goals, tracked in `docs/goals/REGISTRY.md`. It is the worked
example: copy its shape for your project.

## Repository map

```
ENTRY.md                 master entry protocol — start here
core/                    rules, phase model, activation, ownership, human acts, templates, core skills
phases/NN_*/             10 lifecycle phases: entry, gates, artifacts, templates, skills
docs/goals/              goal graph (dogfood example) + registry + metrics
docs/design-decisions/   ADR index (D1–D25, L1–L7)
docs/sessions/           session logs (raw-output evidence)
bin/                     render_goal_prompt.py — goal → one-prompt package
validators/              validate.py — 19 repo checks + self-test
adapters/                RULES_HINTS template + host shims
exports/                 single-file paste bundles
.github/workflows/       CI: validator green required to merge (L5)
```

## License & attribution

MIT — see `LICENSE`. Lineage from GPL-3.0 and MIT sources is acknowledged in `NOTICE`. Releases 1.0.0 through 1.2.0 remain GPL-3.0.
Authorship: `AUTHORS`. Decisions: `docs/design-decisions/`.
