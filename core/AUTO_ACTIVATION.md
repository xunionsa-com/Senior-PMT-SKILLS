> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# AUTO_ACTIVATION — Implicit Skill & Rule Binding (trigger map)

No goal executes with rules or delegates "on request" — they bind by default, activate by context, and cannot be opted out of (only escalated). Machine-checkable; enforced by validator check #14.

## Binding layers (every rendered prompt, in order)

1. **Constitutional (always):** ENTRY.md prohibitions + precedence + the goal's cited gates expanded verbatim from core/RULES.md + project RULES_HINTS.md adapter.
2. **Always-on delegates (always):** agent-health-context-manager · documentation-knowledge-base · stakeholder-communication-reporter.
3. **Context-derived delegates (this table).**
4. **Explicit:** the goal's own `skills:` field (additional domain skills only — phase-colocated delegates never need listing).

## Trigger map

| Trigger (event / context) | Auto-activated delegate skill |
|---|---|
| Session start / goal-graph load | master-entry-orchestrator |
| Phase transition (open or close) | cross-skill-phase-transition-orchestrator |
| >1 READY goal (parallel fan-out) | parallel-multi-agent-implementation-orchestrator |
| Phase 01 entry | project-analysis-planning-orchestrator |
| Phase 06 entry | multi-environment-promotion + experimentation-ab-testing-metrics |
| Phase 07 entry | operations-observability-orchestrator + security-operations-secops + data-operations-dataops + cost-optimization-finops |
| Phase 08 entry | continuous-evolution-debt-manager |
| touches_pii=true or compliance regime declared | compliance-audit-automation |
| Goal BLOCKED, or FAILED after max retries | stakeholder-communication-reporter (escalation) |
| Context-window pressure mid-goal | agent-health-context-manager (rotation/handoff) |
| Any skill added / changed / deprecated | skill-governance-meta-manager |

## Token discipline

Implicit = automatic activation, not full-text injection. The renderer injects the relevant slice (cited rules verbatim, skill entry points); full texts are read from the repo on demand.

## Enforcement

Validator check #14 verifies that every DONE or VERIFYING goal cites gate IDs or a file path in its Evidence section. It does not check the trigger map, skill names, or phase-transition references; those checks are not implemented. Until they are, the binding is a convention, not a machine guarantee (see docs/design-decisions D30).
