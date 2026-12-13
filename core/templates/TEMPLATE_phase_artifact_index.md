> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Phase Artifact Index — `phases/<NN>_<slug>/_index.md`

The canonical set of artifacts for a phase (DOC-02). Each row is one file, produced from its
template (DOC-03), linked from the phase index (DOC-04). Mark each row with the file path
or `N/A — <reason>`. A missing row without a reason fails DOD-08.

| # | Artifact | Template | Rule |
|---|---|---|---|
| 1 | Implementation plan | `phases/03_implementation/templates/TEMPLATE_implementation_plan.md` | DOC-03 |
| 2 | Task todo (per task, plus phase master todo) | `core/templates/TEMPLATE_task_todo.md` | DOC-02 |
| 3 | Architecture delta (in `architecture.md`) | `phases/02_architecture_design/templates/TEMPLATE_architecture_delta.md` | DOC-04 |
| 4 | Use case file (all functions, every operation) | `phases/02_architecture_design/templates/TEMPLATE_spec_artifact.md` | DOC-03 |
| 5 | Use case descriptions, flow of actions, flow of events | `phases/02_architecture_design/templates/TEMPLATE_spec_artifact.md` | DOC-03 |
| 6 | Data flow diagram with DB transactions | `phases/02_architecture_design/templates/TEMPLATE_behavioral_models.md` | DOC-03 |
| 7 | Non-functional requirements (metrics per function) | `phases/01_analysis_requirements/templates/TEMPLATE_nfr_qa.md` | DOD-07 |
| 8 | QA file (quality attributes met) | `phases/01_analysis_requirements/templates/TEMPLATE_nfr_qa.md` | TST-04 |
| 9 | Security audit and specifications | `phases/05_security_defense/templates/TEMPLATE_threat_model.md` | SEC-04 |
| 10 | State machines (zero-to-end states, transitions, data) | `phases/02_architecture_design/templates/TEMPLATE_behavioral_models.md` | DOC-03 |
| 11 | Sequence diagram (separate section or file) | `phases/02_architecture_design/templates/TEMPLATE_behavioral_models.md` | DOC-03 |
| 12 | Activity diagram (one per use case) | `phases/02_architecture_design/templates/TEMPLATE_behavioral_models.md` | DOC-03 |
| 13 | UI/UX specification (if UI is involved) | `phases/02_architecture_design/templates/TEMPLATE_spec_artifact.md` | UI-01 |
| 14 | Test plan and test cases (all levels) | `phases/04_testing_quality/templates/TEMPLATE_test_plan.md` | TST-01 |
| 15 | Permissions and roles matrix | `core/templates/TEMPLATE_permissions_matrix.md` | IMP-03 |
| 16 | Phase audit and tracking | `core/templates/TEMPLATE_phase_audit.md` | AUD-01 |

## Roll-up linkage (mandatory)

`phases/<NN>_<slug>/_index.md` links all 16 rows → `docs/phases/README.md` (if present) →
`development_phases_entry.md` → `all_in_one_track.md`.

Note: the last two links name files this repository does not yet contain. Until they exist,
the phase index is the top of the chain.
