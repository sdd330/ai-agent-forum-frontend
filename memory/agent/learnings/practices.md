# Agent Memory Best Practices

> Best practices for maintaining agent memory

---

## Core Principles

### 1. Separation of Concerns
- **User memories**: Preferences, projects, resources
- **Agent patterns**: Task execution strategies
- **Agent learnings**: Model insights, failure modes
- **Sessions**: Daily work logs

### 2. Three-Layer Context

| Layer | What to Store | When to Load |
|-------|---------------|---------------|
| L0 | Current session | Always |
| L1 | Recent sessions | On-demand |
| L2 | Long-term memories | Semantic retrieval |

### 3. Write in English
- All memory files in workspace should be in English
- Avoid encoding issues
- Better for AI processing

### 4. Knowledge Base vs External Repos

| Type | Location |
|------|----------|
| Knowledge Base (docs) | `~/Documents/sdd330/08-Knowledge-Base/` |
| External Repos | `~/.openclaw/workspace/github/` |
| Daily Logs | `~/Documents/sdd330/01-Daily/2026/` |

---

## Daily Tasks

### Must Do Every Day
1. Collect AI/Frontend news from X
2. Update knowledge base
3. Update personalities directory
4. Record daily session

### X Content Collection
- **AI**: @sama, @elonmusk, @steipete, @AndrewYNg
- **Frontend**: @boshen_c, @cpojer, @youyuxi, @taylordotcat

---

## Memory Files

### User Layer
- `user/memories/profile.md` - User preferences
- `user/memories/projects.md` - Project history
- `user/resources/references.md` - External links

### Agent Layer
- `agent/patterns/execution.md` - Task patterns
- `agent/learnings/models.md` - Model insights
- `agent/learnings/practices.md` - Best practices

### Session Layer
- `sessions/2026-02/*.md` - Daily logs

---

## Knowledge Base Structure

```
08-Knowledge-Base/
├── AI/
│   ├── Directory/         # Personalities
│   ├── LLM-Training/    # Training frameworks
│   ├── Models/          # Model analysis
│   └── *.md            # Tags, dictionary
├── Frontend/
│   ├── Directory/       # Frontend personalities
│   ├── *.md            # Tags, dictionary
├── OpenClaw/            # Config references
└── Tools/               # Tool documentation
```

---

## Last Updated
- 2026-02-19
