# Agent Learnings - 学习总结

> Key lessons and improvements

---

## Model Selection

### Primary: MiniMax-M2.5
- ✅ More stable than GLM-5
- ✅ Better for agent tasks
- ✅ Faster responses

### Fallback: GLM-5 (智谱)
- ⚠️ Has issues:
  - Timeout errors
  - Generates poor commands (e.g., broken find)
  - API 400 errors
- **Lesson**: GLM-5 is unreliable for agent work

---

## System Improvements (2026-02-18)

### Issues Fixed

| Issue | Root Cause | Solution |
|-------|-----------|----------|
| 6 timeouts | Too many ops | timeoutSeconds=600 |
| 2 rate limits | Fast API calls | Added delays |
| Edit failures | No read-first | Always read before edit |
| Context overflow | Large files | head -N limit |

### Config Changes

```yaml
agents:
  defaults:
    timeoutSeconds: 600
    
models:
  providers:
    minimax:
      model: MiniMax-M2.5
    zai:
      model: glm-5
      # Use only for specific tasks
```

---

## Today 2026-02-19

### Learned Today

1. **Frontier Model Training** - SmolLM3, Intellect 3, Hermes 4 patterns
2. **MiniMind** - Complete LLM training framework
3. **Apple MLX** - M4 chip training feasibility
4. **OpenViking** - Context database with memory evolution
5. **Reasoning Models** - Sebastian Raschka's book
6. **GLM-5 Issues** - Real problems confirmed by user

---

## GLM-5 Real Issues

### Confirmed Problems
- ❌ Timeout errors
- ❌ Poor command generation
- ❌ API errors (400)
- ❌ Agent task failures

### Technical Causes
- 256 expert MoE complexity
- MLA new architecture instability
- Benchmark overfitting

### Recommendation
> Use MiniMax-M2.5 as primary, GLM-5 only for specific tests

---

## Last Updated
- 2026-02-19 07:20 GMT+4
