> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Clarification Question — format (COM-01, COM-02)

Stop and ask before building when a requirement is ambiguous. Batch all open questions into one message.

```
Q1: <the ambiguity, in one sentence>
Options:
  A) <option>
  B) <option>
  C) <option>
RECOMMENDED: <option> — <one-line reasoning>. Awaiting your confirmation.
```

## Choices that are never decided silently

Surface these to the human every time, even when a default looks obvious:

- Data-destructive operations (deletes, drops, mass updates, irreversible migrations)
- Authentication or authorization model changes
- Stack deviations from the adapter's stack (ADP-01)
- Security trade-offs and any accepted residual risk
- Scope cuts

A silent default on a material ambiguity is a GEN-03 risk: a guess presented as a decision.
