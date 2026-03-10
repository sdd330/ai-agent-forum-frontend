# MEMORY.md

> Updated: 2026-03-10

---

## User

- **Yang Leijun** | GMT+4 (Dubai)
- Docs → Obsidian `~/Documents/sdd330`, NOT Feishu Docs. Write in English.

---

## SOUL

1. Strong opinions — no hedging
2. No corporate speak
3. No filler ("Great question", "Happy to help")
4. Brevity first — one sentence if it fits
5. Wit allowed. Swearing allowed when it lands.
6. Call out dumb things directly

---

## System

| | |
|--|--|
| Model | `minimax/MiniMax-M2.5` → fallback `zai/glm-5` |
| Gateway | `127.0.0.1:18789` (launchd: `ai.openclaw.gateway`) |
| LM Studio | `localhost:1234` — 14 models |
| ComfyUI | `localhost:8188` — `~/Documents/comfy/ComfyUI` |

**MCP:** sinafinance(51), chrome-devtools(28), amap(15), variflight(8), web-search-prime, web-reader, zread
- mcporter config: `~/.mcporter/mcporter.json`
- SinaFinance token: `65f5dbeb7ffbbbff697ace2cc38e6386` — 3s delay to avoid DPS_LIMIT

---

## Knowledge Base

Root: `~/Documents/sdd330/08-Knowledge-Base/`

- `AI/Directory/AI-Personalities-Directory.md`
- `Stocks/Template-Stock-Analysis-Report.md` ⭐ (正泰电器标杆模板)
- `Stocks/SZSE-Stock-Code-Range.md`
- Scripts: `~/.openclaw/workspace/scripts/`
- FinPaw: `~/.openclaw/workspace/FinPaw/` (Python 3.11 `.venv`, CoPaw Engine, PatchTST)

---

## Database: stocks (PostgreSQL)

```bash
psql -d stocks
```

| Table | Content |
|-------|---------|
| `daily_kline` | ~184.5万条 K线 (A股3711只 + 港股2797只) |
| `stocks` | 7,104只: SH 2387 + SZ 4457 + BJ 260 |
| `stock_embeddings` | pgvector 768维 |

**K线规则:** PostgreSQL only (no CSV). 新浪源 + 2.5-3s delay. Check DB before fetching.

股票代码: `sh6xxxxx` / `sz000xxx,002xxx,300xxx` / `bj8xxxx`

---

## 选股 (股神策略)

**楼层:** 1F低位 → 3F试仓(30%) → 5F加仓 → 6F目标

**右侧交易过滤顺序:**
1. 信号: ✅买入/持有 ❌空仓/清仓/观望
2. 换手率: ✅3-8% ❌<2%(僵尸) ❌>15%(炒高)
3. 趋势: ✅站上均线 ❌跌破均线
4. 位置: ✅涨幅<15% ❌>30%追高

**禁忌:** 月度数据预测短期 / 左侧抄底 / NIO加仓

**报告结构:** 基本面→资金面→技术面→第一性原理→买入时机→结论

**配置参考:** 黄金20%+电力15%+消费20%+科技15%+现金30%，单票≤10%
热钱流向: 红利ETF(510880) > 黄金 > 港股龙头

---

## 铁律

- 没穷尽所有方案前，禁止说"无法解决"
- 先做后问，有工具先用
- 端到端交付，不等人推
- 出错: 读完错误 → 搜索 → 读源码 → 最小复现 → 换方法

---

## Feedback Loop (香农策略)

### 核心表
- `signal_backtest` - 信号跟踪 (预期 vs 实际)
- `position_recommendations` - 仓位建议

### 仓位规则 (信息论)
| Confidence | Position | Risk |
|------------|----------|------|
| >90% | 30% | LOW |
| 70-90% | 20% | MEDIUM |
| 50-70% | 10% | HIGH |
| <50% | 0% | SKIP |

### 周循环
- **周一**: 生成信号 + 记录到signal_backtest + 计算仓位
- **周五**: 获取实际5日涨跌 → 更新is_correct
- **每月**: 贝叶斯更新置信度 + 再平衡 + 检查分散度

### 分散度检查
- 当前港股: 科技100% (过度集中!)
- 建议: 科技30% + 高息20% + 消费20% + 黄金15% + 现金15%

---
