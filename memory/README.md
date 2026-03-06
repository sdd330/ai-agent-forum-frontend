# OpenClaw Memory System (OpenViking-inspired)

> New memory structure inspired by OpenViking Context Database

---

## Directory Structure

```
memory/
├── user/
│   ├── memories/          # User long-term memories
│   │   ├── profile.md     # User profile & preferences
│   │   └── projects.md    # Project history
│   └── resources/         # Knowledge references
│       └── references.md  # Links and resources
├── agent/
│   ├── patterns/          # Task execution patterns
│   │   └── execution.md   # Successful patterns
│   └── learnings         # Agent learnings
│       └── models.md     # Model insights
└── sessions/             # Session history
    └── 2026-02/
        ├── 2026-02-15.md
        ├── 2026-02-16.md
        ├── 2026-02-17.md
        ├── 2026-02-18.md
        └── 2026-02-19.md
```

---

## Three-Layer Context (L0/L1/L2)

| Layer | Content | Load Strategy |
|-------|---------|---------------|
| **L0** | Current session | Always loaded |
| **L1** | Recent sessions (7 days) | On-demand |
| **L2** | Long-term memories | Semantic检索 |

---

## Usage

### Load User Profile
```
viking://user/memories/profile.md
```

### Load Project Context
```
viking://user/memories/projects.md
```

### Load Agent Patterns
```
viking://agent/patterns/execution.md
```

### Load Session
```
viking://session/2026-02-19.md
```

---

## Philosophy

Inspired by OpenViking's design:
- ✅ Filesystem paradigm for unified context
- ✅ Tiered context loading to save tokens
- ✅ Directory-based retrieval
- ✅ Automatic session commit (future)

---

## MIGRATED (2026-02-19)

This structure replaces the old flat memory system.
