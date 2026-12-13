> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**
> Reference document (not part of the rule catalog). Imported unchanged below the next line from `development_monitoring_rules.md` (SHA-256 124f8727… local `.opencode/rules`; identical apart from line endings to the skill-senior-full-stack repository copy, fc25ddc3…). See D43.

# Development Monitoring Rules — Exhaustive Super Rules Framework

> **Version:** 1.0 | **Last Updated:** 2026-08-12  
> **Classification:** MANDATORY — Zero exceptions without explicit architectural review  
> **Scope:** All repositories, all environments, all team members, all AI-generated code  
> **Enforcement:** Automated gates + human review + AI audit trail

---

## Table of Contents
1. [Rule Governance](#1-rule-governance)
2. [Repository & Code Rules](#2-repository--code-rules)
3. [CI/CD Pipeline Rules](#3-cicd-pipeline-rules)
4. [Testing & Quality Gates](#4-testing--quality-gates)
5. [Security & Compliance Rules](#5-security--compliance-rules)
6. [Architecture & Design Rules](#6-architecture--design-rules)
7. [Deployment & Release Rules](#7-deployment--release-rules)
8. [Monitoring & Observability Rules](#8-monitoring--observability-rules)
9. [Incident & Maintenance Rules](#9-incident--maintenance-rules)
10. [AI & Automation Rules](#10-ai--automation-rules)
11. [Team & Collaboration Rules](#11-team--collaboration-rules)
12. [Documentation & Knowledge Rules](#12-documentation--knowledge-rules)
13. [Audit & Compliance Rules](#13-audit--compliance-rules)
14. [Violation & Escalation Protocol](#14-violation--escalation-protocol)

---

## 1. Rule Governance

### 1.1 Rule Authority
- **RULE-001:** These rules are non-negotiable. No developer, including seniors and architects, may bypass them without a documented, approved exception (see Rule 14).
- **RULE-002:** Rule changes require a formal RFC (Request for Comments), team review, and approval by 2+ architects.
- **RULE-003:** All rules are versioned, timestamped, and stored in version control alongside the codebase.
- **RULE-004:** New rules take effect 48 hours after merge to allow team adaptation. Emergency rules take effect immediately with team notification.
- **RULE-005:** Quarterly rule audit: every rule is reviewed for relevance, effectiveness, and adoption rate.

### 1.2 Rule Categories
| Severity | Color | Action | Examples |
|----------|-------|--------|----------|
| **CRITICAL** | 🔴 | Blocks merge, triggers incident | Security vuln, data loss risk |
| **HIGH** | 🟠 | Blocks merge, requires immediate fix | Test failure, coverage drop |
| **MEDIUM** | 🟡 | Warning, must fix before next release | Code smell, complexity spike |
| **LOW** | 🟢 | Advisory, tracked for trend | Naming inconsistency, minor style |
| **INFO** | 🔵 | Informational only | Suggestion, best practice tip |

---

## 2. Repository & Code Rules

### 2.1 Repository Structure (CRITICAL)
- **RULE-101:** Every repository MUST have: `README.md`, `CONTRIBUTING.md`, `LICENSE`, `.gitignore`, and this rules file.
- **RULE-102:** Monorepos MUST use consistent structure: `/apps`, `/packages`, `/tools`, `/docs`, `/infra`.
- **RULE-103:** No binary files, secrets, or environment files in version control. EVER.
- **RULE-104:** Branch naming: `feature/TICKET-short-desc`, `bugfix/TICKET-short-desc`, `hotfix/TICKET-short-desc`, `release/vX.Y.Z`.
- **RULE-105:** Commit messages MUST follow Conventional Commits: `type(scope): subject [TICKET]`.
- **RULE-106:** Maximum PR size: 400 lines changed. Exceeding requires architectural justification.
- **RULE-107:** No direct pushes to `main`, `master`, `develop`, or `release/*`. ALL changes via PR.
- **RULE-108:** PR description MUST include: What, Why, How, Testing evidence, Screenshots (if UI), and linked ticket.

### 2.2 Code Submission (CRITICAL)
- **RULE-201:** Pre-commit hooks MUST pass before commit: lint, format, type-check, and secret-scan.
- **RULE-202:** No TODO/FIXME without ticket reference: `// TODO(#TICKET): description by YYYY-MM-DD`.
- **RULE-203:** No commented-out code. Delete it. VCS remembers.
- **RULE-204:** No `console.log`, `print`, or debug statements in production code. Use structured logging.
- **RULE-205:** No hardcoded values: magic numbers, URLs, credentials, or environment-specific config in code.
- **RULE-206:** All public APIs MUST have JSDoc/JavaDoc with params, returns, throws, and examples.
- **RULE-207:** No functions > 20 lines. No classes > 200 lines. No files > 500 lines. Exceptions require ADR.
- **RULE-208:** Cyclomatic complexity ≤ 10 per function. Cognitive complexity ≤ 15 per function.
- **RULE-209:** Code duplication ≤ 3% per module. Duplicated logic MUST be extracted.
- **RULE-210:** All imports MUST be organized: external → internal → relative, alphabetically within groups.

### 2.3 Language-Specific (HIGH)
- **RULE-211 (TypeScript):** Strict mode enabled. No `any` without suppression comment and justification.
- **RULE-212 (Python):** Type hints on all public functions. No bare `except:` clauses.
- **RULE-213 (Go):** `gofmt` and `golint` must pass. Error handling explicit, never ignored.
- **RULE-214 (Java):** No raw types. Lombok used sparingly. Immutable objects preferred.
- **RULE-215 (SQL):** No `SELECT *`. Parameterized queries mandatory. Index usage verified in PR.
- **RULE-216 (Shell):** ShellCheck passes. No `set -e` bypass without explicit handling.

---

## 3. CI/CD Pipeline Rules

### 3.1 Pipeline Configuration (CRITICAL)
- **RULE-301:** All CI/CD configuration is code. No manual UI configuration in CI platforms.
- **RULE-302:** Pipeline definitions stored in `.github/workflows/`, `.gitlab-ci.yml`, or equivalent in VCS.
- **RULE-303:** Every PR triggers: lint → type-check → unit tests → integration tests → security scan → build.
- **RULE-304:** Pipeline MUST complete in < 15 minutes for PR validation. > 15 min requires optimization.
- **RULE-305:** Pipeline failures MUST block merge. No override without 2+ senior approvals.
- **RULE-306:** All pipeline steps MUST have timeout: default 10 minutes, max 30 minutes.
- **RULE-307:** Pipeline secrets MUST use platform secret management (GitHub Secrets, Vault, etc.). No env vars in config.
- **RULE-308:** Pipeline artifacts MUST be signed and checksum-verified before deployment.

### 3.2 Build & Artifact Rules (HIGH)
- **RULE-309:** Reproducible builds: lockfiles committed, deterministic dependency resolution.
- **RULE-310:** Build logs retained for 90 days minimum. Error logs permanently archived.
- **RULE-311:** Docker images: multi-stage builds, non-root user, minimal base image, scanned before push.
- **RULE-312:** Semantic versioning enforced: `MAJOR.MINOR.PATCH` with changelog for every release.
- **RULE-313:** No deployment from local machines. ALL deployments from CI/CD only.
- **RULE-314:** Rollback plan documented and tested before every production deployment.

---

## 4. Testing & Quality Gates

### 4.1 Test Requirements (CRITICAL)
- **RULE-401:** No PR merged without ALL tests passing: unit, integration, and applicable E2E.
- **RULE-402:** Code coverage ≥ 80% line coverage, ≥ 70% branch coverage. Critical paths: 100%.
- **RULE-403:** New code MUST include tests. No exceptions. Untested code is broken code.
- **RULE-404:** Flaky tests: 3 strikes policy. Fail 3 times → disabled, ticket created, must fix in 48 hours.
- **RULE-405:** Test execution time: unit tests < 100ms each, full suite < 5 minutes locally.
- **RULE-406:** Mock external dependencies. No network calls in unit tests. No database in unit tests.
- **RULE-407:** E2E tests run on staging only, never on production data.
- **RULE-408:** Performance tests run on every release candidate. Baseline established, regression > 10% blocked.

### 4.2 Quality Metrics (HIGH)
- **RULE-409:** SonarQube quality gate MUST pass: 0 critical issues, 0 blocker issues, < 5 major issues.
- **RULE-410:** Code review MUST be completed by 2+ reviewers. 1 approval insufficient.
- **RULE-411:** Review turnaround: 24 hours maximum. > 24 hours escalates to team lead.
- **RULE-412:** Review comments MUST be resolved before merge. No unresolved conversations.
- **RULE-413:** AI-generated code MUST be explicitly labeled in PR description and undergo stricter review.
- **RULE-414:** Security scan (SAST + DAST) MUST pass before merge. Any HIGH/CRITICAL vuln blocks merge.
- **RULE-415:** Dependency scan MUST pass. No known CVEs in direct dependencies.

### 4.3 Test Data & Environments (MEDIUM)
- **RULE-416:** Test data MUST be synthetic or anonymized. No production data in non-prod.
- **RULE-417:** Test environments MUST mirror production: same versions, same config schema, scaled down.
- **RULE-418:** Database migrations tested on copy of production schema before deployment.

---

## 5. Security & Compliance Rules

### 5.1 Security Baseline (CRITICAL)
- **RULE-501:** OWASP Top 10 mitigation mandatory: injection, auth, sensitive data, XXE, broken access control, etc.
- **RULE-502:** All secrets (API keys, DB passwords, tokens) in secret manager. NONE in code, config, or logs.
- **RULE-503:** Encryption at rest (AES-256) and in transit (TLS 1.3 minimum). No exceptions.
- **RULE-504:** Authentication: MFA enforced for all admin access. SSO for team access.
- **RULE-505:** Authorization: RBAC with least privilege. Regular access audits quarterly.
- **RULE-506:** Input validation: whitelist approach on ALL boundaries. Sanitize ALL output.
- **RULE-507:** No SQL injection possible: ORM or parameterized queries ONLY.
- **RULE-508:** No XSS possible: context-aware escaping, CSP headers, and output encoding.
- **RULE-509:** Dependency scanning runs on every build. CRITICAL CVE = immediate patch or waiver with risk acceptance.
- **RULE-510:** Penetration testing: annual external, quarterly internal, after major architecture changes.

### 5.2 Compliance (CRITICAL)
- **RULE-511:** GDPR: data minimization, purpose limitation, retention policies, and deletion capabilities.
- **RULE-512:** Data classification: Public, Internal, Confidential, Restricted. Handled accordingly.
- **RULE-513:** Audit logging: all data access, modifications, and admin actions logged immutably.
- **RULE-514:** Privacy by design: PII pseudonymized where possible, encrypted always.
- **RULE-515:** Regulatory requirements (HIPAA, SOC2, ISO 27001) mapped to controls, tested quarterly.

---

## 6. Architecture & Design Rules

### 6.1 Design Principles (HIGH)
- **RULE-601:** All architectural decisions documented in ADR (Architecture Decision Record).
- **RULE-602:** No new technology introduction without ADR, PoC, and team review.
- **RULE-603:** Microservice boundaries align with business domains (DDD bounded contexts).
- **RULE-604:** API contracts versioned and backward-compatible within major version.
- **RULE-605:** Database schema changes backward-compatible: add before remove, never rename in place.
- **RULE-606:** Event-driven systems: idempotent consumers, at-least-once delivery, dead letter queues.
- **RULE-607:** Circuit breakers on ALL external service calls. Fallbacks documented and tested.
- **RULE-608:** Rate limiting on ALL public APIs. DDoS protection configured.

### 6.2 Scalability & Resilience (HIGH)
- **RULE-609:** Horizontal scaling designed from day one. No single points of failure.
- **RULE-610:** Caching strategy documented: what, where, TTL, invalidation strategy.
- **RULE-611:** Database: read replicas for read-heavy workloads, connection pooling, query optimization.
- **RULE-612:** Message queues: durability confirmed, consumer scaling configured, poison pill handling.
- **RULE-613:** Graceful degradation: core functionality works even when dependencies fail.

---

## 7. Deployment & Release Rules

### 7.1 Deployment Process (CRITICAL)
- **RULE-701:** Blue-green or canary deployment for production. No direct in-place updates.
- **RULE-702:** Feature flags for all new features. Can enable/disable without deployment.
- **RULE-703:** Deployment windows: production deploys during low-traffic windows only.
- **RULE-704:** Deployment checklist completed and signed off before every production deploy.
- **RULE-705:** Automated rollback: health checks fail → automatic rollback within 5 minutes.
- **RULE-706:** Database migrations run before app deployment. Backward-compatible only.
- **RULE-707:** Post-deployment verification: smoke tests, critical path validation, and metric verification.
- **RULE-708:** Deployment notifications: Slack/Teams alert to team on start, success, and failure.

### 7.2 Release Management (HIGH)
- **RULE-709:** Release notes mandatory: features, fixes, breaking changes, migration steps, known issues.
- **RULE-710:** Semantic versioning strictly enforced. Breaking change = MAJOR bump.
- **RULE-711:** Hotfix process: branch from production tag, fix, test, deploy, merge back to develop.
- **RULE-712:** Release candidate tagged and deployed to staging 48 hours before production.

---

## 8. Monitoring & Observability Rules

### 8.1 Metrics (CRITICAL)
- **RULE-801:** RED metrics for every service: Requests, Errors, Duration (latency).
- **RULE-802:** USE metrics for infrastructure: Utilization, Saturation, Errors.
- **RULE-803:** Business metrics: conversion, revenue, user engagement — not just technical.
- **RULE-804:** Metric cardinality controlled: no unbounded labels (user_id, email, etc.).
- **RULE-805:** Alerting thresholds: based on SLOs/SLIs, not arbitrary numbers.
- **RULE-806:** Alert fatigue prevention: actionable alerts only. Page for symptoms, not causes.

### 8.2 Logging (HIGH)
- **RULE-807:** Structured JSON logs ONLY. No plain text parsing.
- **RULE-808:** Log levels: ERROR and above → immediate alert. WARN → dashboard. INFO → searchable.
- **RULE-809:** Correlation IDs: every request has unique ID, propagated across all services.
- **RULE-810:** Sensitive data: NEVER logged. Mask PII, tokens, and passwords automatically.
- **RULE-811:** Log retention: 30 days hot, 90 days warm, 1 year cold archive for compliance.

### 8.3 Tracing (HIGH)
- **RULE-812:** Distributed tracing enabled across ALL services. 100% sampling for errors, 1% for success.
- **RULE-813:** Trace spans named by operation, not function name: `process_payment` not `processPayment`.
- **RULE-814:** Critical path traces: user registration, checkout, payment, data export.

### 8.4 Dashboards & Alerting (MEDIUM)
- **RULE-815:** Service dashboard per service: health, traffic, errors, latency, saturation.
- **RULE-816:** On-call rotation defined, documented, and tested monthly.
- **RULE-817:** Alert runbooks: every alert has a linked runbook with diagnosis and remediation steps.
- **RULE-818:** False positive tracking: alert that fires > 3 times without action → threshold or logic review.

---

## 9. Incident & Maintenance Rules

### 9.1 Incident Response (CRITICAL)
- **RULE-901:** Incident declared within 5 minutes of detection. No silent failures.
- **RULE-902:** Incident commander assigned immediately. Single point of coordination.
- **RULE-903:** Communication: internal status page updated every 15 minutes during active incident.
- **RULE-904:** Customer communication: public status page for user-facing outages.
- **RULE-905:** Severity classification: SEV1 (critical), SEV2 (major), SEV3 (minor), SEV4 (low).
- **RULE-906:** SEV1 response: all-hands, war room, executive notification within 30 minutes.
- **RULE-907:** Post-incident review: within 48 hours for SEV1/SEV2, within 1 week for SEV3.
- **RULE-908:** Post-incident action items: tracked in ticket system, resolved within SLA.

### 9.2 Maintenance Windows (HIGH)
- **RULE-909:** Scheduled maintenance: announced 72 hours in advance, during low-traffic windows.
- **RULE-910:** Emergency maintenance: justified, documented, and reviewed in next retro.
- **RULE-911:** Dependency updates: security patches within 48 hours, minor updates monthly, major updates quarterly.
- **RULE-912:** Technical debt budget: 20% of sprint capacity allocated to refactoring and debt reduction.

---

## 10. AI & Automation Rules

### 10.1 AI-Generated Code (CRITICAL)
- **RULE-1001:** ALL AI-generated code MUST be labeled in PR with `AI-GENERATED` tag and model used.
- **RULE-1002:** AI code MUST pass ALL human review gates with stricter scrutiny.
- **RULE-1003:** No AI-generated code committed without human understanding and validation.
- **RULE-1004:** AI-generated tests MUST be reviewed for edge cases, false positives, and coverage gaps.
- **RULE-1005:** AI-generated documentation MUST be fact-checked against actual implementation.
- **RULE-1006:** Custom AI models: versioned, trained on approved datasets, evaluated before deployment.
- **RULE-1007:** AI model outputs: logged, monitored for drift, and audited for bias/security.

### 10.2 Automation Standards (HIGH)
- **RULE-1008:** All repetitive manual processes MUST have automation ticket or justification.
- **RULE-1009:** Automation scripts: tested, versioned, and monitored like production code.
- **RULE-1010:** Self-healing: automated recovery for known failure modes with escalation on repeated failure.
- **RULE-1011:** AI-assisted monitoring: anomaly detection on metrics, logs, and traces with human validation.

---

## 11. Team & Collaboration Rules

### 11.1 Communication (MEDIUM)
- **RULE-1101:** Technical decisions: documented in ADR or team wiki, not just verbal.
- **RULE-1102:** Knowledge sharing: weekly tech talks, monthly architecture reviews.
- **RULE-1103:** Code ownership: CODEOWNERS file defines reviewers per module. No orphan code.
- **RULE-1104:** Onboarding: new team members complete codebase walkthrough within first week.
- **RULE-1105:** Cross-team dependencies: formal interface contracts, SLA definitions, and escalation paths.

### 11.2 Work Management (MEDIUM)
- **RULE-1106:** Tickets: every task has ticket with acceptance criteria, estimate, and linked PR.
- **RULE-1107:** Sprint planning: capacity-based, not velocity-based. 20% buffer for unplanned work.
- **RULE-1108:** Daily standup: blockers only, not status reports. Max 15 minutes.
- **RULE-1109:** Retrospectives: every sprint, action items tracked, not just discussed.
- **RULE-1110:** Technical debt: visible on board, prioritized quarterly, never ignored.

---

## 12. Documentation & Knowledge Rules

### 12.1 Documentation Requirements (HIGH)
- **RULE-1201:** README per repository: setup, build, test, deploy, architecture overview.
- **RULE-1202:** API documentation: OpenAPI/Swagger, auto-generated, always in sync with code.
- **RULE-1203:** Runbooks: every alert, every manual process, every incident type.
- **RULE-1204:** ADRs: every architectural decision, stored in `/docs/architecture/adr/`.
- **RULE-1205:** Onboarding guide: step-by-step, tested monthly by new hire or volunteer.

### 12.2 Knowledge Management (MEDIUM)
- **RULE-1206:** Wiki/Confluence: searchable, organized, and maintained. No stale pages > 6 months.
- **RULE-1207:** Decision logs: why rejected alternatives, not just chosen solution.
- **RULE-1208:** Code comments: explain WHY, not WHAT. WHAT should be obvious from code.
- **RULE-1209:** Diagrams: C4 model for architecture, sequence diagrams for flows, ER diagrams for data.

---

## 13. Audit & Compliance Rules

### 13.1 Audit Trail (CRITICAL)
- **RULE-1301:** All code changes: attributed to developer, linked to ticket, timestamped, immutable.
- **RULE-1302:** All deployments: who, what, when, where, why — logged permanently.
- **RULE-1303:** All access: login, logout, privilege escalation, data access — logged and retained 1 year.
- **RULE-1304:** All rule exceptions: documented, approved, time-bounded, and reviewed.
- **RULE-1305:** Quarterly compliance audit: automated checks + manual sample review.

### 13.2 Compliance Automation (HIGH)
- **RULE-1306:** Policy-as-code: compliance rules encoded and enforced in CI/CD.
- **RULE-1307:** SBOM (Software Bill of Materials): generated per release, archived permanently.
- **RULE-1308:** Data retention: automated enforcement of retention policies with audit trail.
- **RULE-1309:** Access reviews: quarterly automated report + manager attestation.

---

## 14. Violation & Escalation Protocol

### 14.1 Violation Handling
| Severity | First Offense | Repeat Offense | Pattern (3+) |
|----------|--------------|----------------|--------------|
| CRITICAL | Immediate revert + incident review | Performance review | Escalation to CTO |
| HIGH | PR blocked + mandatory fix | Team lead notification | Mandatory training |
| MEDIUM | Warning + tracking | Mandatory pair programming | Process improvement ticket |
| LOW | Advisory comment | Trend review | Team retro discussion |

### 14.2 Exception Process
- **RULE-1401:** Exceptions require: written justification, risk assessment, mitigation plan, and 2+ architect approvals.
- **RULE-1402:** Exception tickets: tracked, time-bounded (max 30 days), and reviewed at expiration.
- **RULE-1403:** Emergency exceptions: verbal approval acceptable, written follow-up within 4 hours.
- **RULE-1404:** No exceptions for: security vulnerabilities, data protection violations, or compliance breaches.

### 14.3 Escalation Path
```
Developer → Team Lead → Engineering Manager → VP Engineering → CTO
     ↑           ↑                ↑                  ↑
   Daily      Weekly          Monthly            Quarterly
```

---

## Quick Reference: Rule Count by Severity

| Severity | Count | Blocking |
|----------|-------|----------|
| 🔴 CRITICAL | 35 | YES |
| 🟠 HIGH | 42 | YES |
| 🟡 MEDIUM | 28 | NO (warning) |
| 🟢 LOW | 14 | NO (advisory) |
| 🔵 INFO | 0 | N/A |
| **TOTAL** | **119** | — |

---

## Appendix A: Rule Compliance Dashboard Metrics

- **Rule Adoption Rate:** % of rules automated in CI/CD
- **Violation Rate:** Violations per 1000 lines changed
- **Mean Time to Fix:** Average hours from violation detection to resolution
- **Exception Rate:** % of PRs with approved exceptions
- **Audit Pass Rate:** % of quarterly audits with zero findings
- **Security Scan Pass Rate:** % of builds with zero HIGH/CRITICAL findings
- **Test Flakiness:** % of tests failing non-deterministically
- **Coverage Trend:** Line/branch coverage over time
- **Deployment Frequency:** Deployments per day/week
- **Change Failure Rate:** % of deployments causing incidents
- **Mean Time to Recovery:** Average minutes from incident to resolution
- **Lead Time for Changes:** Hours from commit to production

---

> **End of Development Monitoring Rules**  
> *"Excellence is not an act, but a habit. These rules are the habit."*
