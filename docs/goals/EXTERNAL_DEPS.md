> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# EXTERNAL_DEPS — Third-Party / Vendor Blocks

| Goal | Dependency | State | Unblock path |
|---|---|---|---|
| TASK-P06-003-ci-workflow | GitHub OAuth token lacks `workflow` scope (push of .github/workflows/validate.yml → HTTP 403) | BLOCKED-EXTERNAL since 2026-12-02 | Owner adds the file via GitHub web UI (workflows are editable there) or re-authorizes the [removed] GitHub connection with the `workflow` scope |

Policy: no workarounds for missing token scopes (SEC precedence).
