> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Security Baseline Checklist — <system>

The baseline every system inherits (SEC-01..SEC-10). Where the system's own security spec is
stricter, the stricter rule wins (GEN-07). Mark each item PASS with proof, FAIL, or N/A with a reason.

## 1. Secrets (SEC-01)
- [ ] Secrets live in environment or a secret manager only; repo contains zero secrets
- [ ] `.env*` is gitignored from day zero; a committed `.env.example` lists keys with placeholder values
- [ ] Pre-commit and CI secret scanning (gitleaks or equivalent) is running
- [ ] Any hit: stop, rotate the credential, purge history, then continue

## 2. Identity and access (SEC-02)
- [ ] Authentication on every non-public endpoint
- [ ] Authorization checked server-side on every operation against the permissions matrix
- [ ] Every role × action cell has an enforcement test (UI hiding is not authorization)

## 3. Input and injection defense (SEC-03)
- [ ] Parameterized queries or ORM bindings only; no string-concatenated SQL
- [ ] Schema validation at every boundary; output encoding at rendering
- [ ] Command, path, and template injection defenses in place
- [ ] If LLM features exist: prompt-injection defenses per the system security spec

## 4. Audit (SEC-04)
- [ ] `security-audit-<phase>.md` exists: assets, threat model (STRIDE-lite), attack surface,
      findings table with severity and status, mitigations, residual risk
- [ ] 0 open CRITICAL or HIGH findings at phase close

## 5. Supply chain (SEC-06)
- [ ] Pinned dependencies and a committed lockfile
- [ ] Vulnerability scan in CI: 0 exploitable CRITICAL/HIGH, or a documented exception with an expiry date

## 6. Transport and headers (SEC-07, SEC-08)
- [ ] TLS everywhere
- [ ] Security headers set: CSP, HSTS, X-Frame-Options (or equivalents)
- [ ] Minimal CORS allowlist
- [ ] Rate limiting and brute-force protection on authentication surfaces
- [ ] Sensitive data encrypted at rest; passwords hashed with a slow, salted algorithm

## 7. Resilience and incidents (SEC-09, SEC-10)
- [ ] Automated backups; restore drill evidence recorded for this phase
- [ ] RPO and RTO defined in the system NFRs
- [ ] Security incident register exists; every incident, near-miss, and exception is logged, dated, and dispositioned
