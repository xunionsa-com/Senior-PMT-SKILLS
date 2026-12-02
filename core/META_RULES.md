> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# META_RULES — How the Rules Change

1. Rules change only by amendment: propose in docs/design-decisions/ as an ADR (context, options, decision, consequences).
2. An amendment never weakens a gate to make a current violation pass (absolute prohibition, ENTRY §4).
3. Approved amendments bump VERSION (patch for clarifications, minor for new rules, major for changed numerics) and are logged in CHANGELOG.md (DOC-06).
4. Amendments to gates trigger the methodology-migration check: in-flight goal graphs pinned to an older methodology_version re-lint and re-evidence only changed gates.
5. Retired rule IDs are never reused (same discipline as goal IDs).
