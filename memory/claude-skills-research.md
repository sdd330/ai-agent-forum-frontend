# Claude Skills Research and Improvement Plan

> Goal: Improve efficiency, avoid today's problems

---

## 1. Claude Features Research

### Command-Line Options

| Option | Purpose | Recommendation |
|--------|---------|---------------|
| `--timeout` | Set timeout | Increase timeoutSeconds |
| `--effort high` | High-quality output | Good for source analysis |
| `--max-budget-usd` | Budget control | Avoid waste |
| `--model` | Select model | GLM-5 for complex analysis |
| `--verbose` | Verbose output | For debugging |

### Built-in Skills

**File operations**:
- Read — read files
- Write — write files
- Edit — edit files
- Glob — search files

**Execution**:
- Bash — run commands
- Task — parallel tasks

### Config Improvements

**~/.openclaw/config.json**:
```json
{
  "agents": {
    "defaults": {
      "timeoutSeconds": 300,
      "effort": "high",
      "maxConcurrent": 2
    }
  }
}
```

---

## 2. Today's Problems and Improvements

### Problem Analysis

| Problem | Cause | Fix |
|---------|-------|-----|
| 4 timeouts | timeoutSeconds too low | Increase to 300s |
| Operation stacking | Too many things at once | Step-by-step execution |
| High system load | mediaanalysisd | Check system state first |
| Repeated reads | No cache | SQLite index built |

### Improvement Strategies

**1. Check system state before each operation**
```bash
uptime && ps aux -m | head -5
```

**2. One task at a time**
- Read file → respond
- Update index → respond
- Continue to next

**3. Increase timeout config**
```json
{
  "agents": {
    "defaults": {
      "timeoutSeconds": 300
    }
  }
}
```

---

## 3. Skills Usage Optimization

### File Reading
```
Read file with limit (if needed)
Analyze structure
Update index
Continue
```

### Batch Operations
```
Use Glob to find files
Use Task for parallel processing
```

### Data Storage
```
SQLite index
Avoid repeated reads
Record analysis results
```

---

## 4. Next Actions

1. Increase timeoutSeconds to 300
2. Check system load before each operation
3. One task at a time
4. Continue analyzing yudao source code

---

*Research time: 2026-02-18 14:10 GMT+4*
