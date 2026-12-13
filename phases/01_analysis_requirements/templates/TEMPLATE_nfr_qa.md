> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: MIT · Part of **Senior-PMT-SKILLS**

# Non-Functional Requirements and QA Attributes — <phase or feature>

Two artifacts in one file: NFR metrics per function (canonical item 7) and the QA attribute
record (canonical item 8). Every NFR is a number with a unit and a measurement method.

## 1. NFR metrics per function

| Function | Metric | Target | Measured by | Budget source |
|---|---|---|---|---|
| <function> | <e.g. p95 latency of read> | <≤ 500 ms> | <load test / APM> | adapter "Performance budgets" |

Budgets not listed here default to the adapter's "Performance budgets" section.

## 2. QA attributes met

Nine characteristics of ISO/IEC 25010:2023. Mark a row N/A with a reason if it does not apply.

| Characteristic | Metric | Result | Evidence |
|---|---|---|---|
| Functional suitability | <completeness or correctness rate> | <value> | <link> |
| Performance efficiency | <see section 1> | <value> | <link> |
| Compatibility | <co-existence or interoperability tests passed> | <value> | <link> |
| Interaction capability | <task success rate, from UI-01 review> | <value> | <link> |
| Reliability | <availability or error rate> | <value> | <link> |
| Security | <open CRITICAL/HIGH count> | <0> | <audit link> |
| Maintainability | <complexity or duplication metric> | <value> | <link> |
| Flexibility | <supported targets tested> | <value> | <link> |
| Safety | <hazards identified and mitigated> | <value> | <link> |
