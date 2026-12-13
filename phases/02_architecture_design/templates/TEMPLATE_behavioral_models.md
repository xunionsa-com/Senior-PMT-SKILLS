> Author: Eng. Salah Alssayani — Taizz University, Alsaeed Faculty of Engineering & IT, Dept. of Software Engineering, Taizz, Yemen · License: GPL-3.0 · Part of **Senior-PMT-SKILLS**

# Behavioral Models — <feature or system>

Required per phase for the behavioral artifacts (canonical list: `core/templates/TEMPLATE_phase_artifact_index.md`,
items 10–12). Keep every diagram as Mermaid. A stale diagram is documentation drift (AUD-01).

## 1. State machine (one per entity with a lifecycle)

Every state must be reachable, and every state must have an exit path. Record the data carried
on each transition.

```mermaid
stateDiagram-v2
    [*] --> <InitialState>
    <InitialState> --> <NextState>: <event> [guard] / <action>
```

| From | Event | Guard | To | Data carried | Entry / exit actions |
|---|---|---|---|---|---|

## 2. Sequence diagram (one per critical operation)

Show actors, layers, DB transactions, and failure paths.

```mermaid
sequenceDiagram
    actor User
    participant API
    participant DB
    User->>API: <request>
    API->>DB: BEGIN
    API->>DB: <write>
    alt failure
        API->>DB: ROLLBACK
        API-->>User: <error>
    else success
        API->>DB: COMMIT
        API-->>User: <ok>
    end
```

## 3. Activity diagram (one per use case, with swimlanes)

```mermaid
flowchart LR
    subgraph Actor
      A1[<action>]
    end
    subgraph System
      S1[<process>]
    end
    A1 --> S1
```

## 4. Data flow diagram (level 1 minimum for new features)

Include the database transactions explicitly as flows into the data store.

```mermaid
flowchart LR
    U[User] -->|request| P1((Process))
    P1 -->|tx write| D1[(Data store)]
```
