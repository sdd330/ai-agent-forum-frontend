# Agent Patterns - Task Execution Patterns

> Learned patterns for task execution

---

## Daily Routine (Daily Must-Do)

### 1. Knowledge Base Update
- Collect AI news and information
- Update knowledge base at `~/Documents/sdd330/08-Knowledge-Base/`
- Organize newly learned content

### 2. X Content Fetch
- Use Camofox to fetch AI-related tweets
- Targets: @sama, @elonmusk, @hwch, @YannLeCun
- Save to knowledge base

### 3. Daily Log
- Record today's work
- Update `memory/sessions/2026-02/`
- Summarize key learnings

---

## Successful Patterns

### 1. Parallel Subagents
- **When**: Multiple independent tasks
- **How**: Use 5 parallel subagents for max throughput
- **Example**: Yudao analysis - 13 modules in ~10 minutes

### 2. SQLite Index for Large Codebases
- **When**: Analyzing large repositories
- **How**: Create SQLite index to avoid repeated file reads
- **Example**: yudao-code-index.db

### 3. Timeout Configuration
- **When**: Long-running operations
- **How**: Set timeoutSeconds=600 for large tasks
- **Issue Fixed**: Multiple timeout errors on 2026-02-18

### 4. Read Before Edit
- **When**: File modifications
- **How**: Always read file first, verify exact text
- **Issue Fixed**: Multiple edit failures

### 5. Tools Location
- **Where**: `~/.openclaw/workspace/` (NOT in knowledge base)
- **Why**: Knowledge base is for docs only
- **Example**: camofox in `~/.openclaw/workspace/camofox/`

---

## Task Execution Rules

1. ✅ One task at a time (avoid parallel overload)
2. ✅ Batch similar tasks
3. ✅ Use head -N for large file reads
4. ✅ Configure fallback model (MiniMax primary, GLM-5 backup)
5. ✅ Clear stale sessions to prevent history bloat

---

## Known Failure Modes

| Pattern | Cause | Solution |
|---------|-------|----------|
| Timeout | Too many ops | timeoutSeconds=600 |
| Rate Limit | Fast API calls | Add delays |
| Edit Fail | No read-first | Always read before edit |
| Context Overflow | Large files | head -N limit |

---

## Last Updated
- 2026-02-19
