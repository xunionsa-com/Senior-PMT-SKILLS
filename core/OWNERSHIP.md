> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# OWNERSHIP — Write-Set Collision Map

Maps paths/modules to owning phases/goals so parallel fan-out can detect write collisions BEFORE execution (serialize, never race). Format: one mapping per line.

| Path / module pattern | Owning phase | Owning goal (when active) |
|---|---|---|
| core/ | all (changes via META_RULES only) | — |
| phases/NN_*/ | phase NN | phase goal GOAL-PNN |
| docs/goals/ | orchestrator | current executing goal |
| validators/, bin/ | 08_maintenance_evolution | — |

Rules: (1) a goal declares its write-set in its spec; (2) the orchestrator intersects write-sets of all READY goals before fan-out; (3) collisions serialize by dependency order, then by priority.
