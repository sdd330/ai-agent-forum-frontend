# HK Stock 3-Layer Analysis System

> Built: 2026-03-11

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│ Layer 3: Intelligence (股神策略)                            │
│ - Signals: 买入/持有/观望/清仓                              │
│ - Floors: 1F-6F (楼层系统)                                │
│ - Confidence: 0-100%                                       │
├─────────────────────────────────────────────────────────────┤
│ Layer 2: Knowledge (指标)                                  │
│ - 评分: A/B/C/D                                            │
│ - 动量: 5日/10日/20日                                      │
│ - 量能: 量比/成交量                                         │
│ - 趋势: 站上均线/跌破均线                                   │
├─────────────────────────────────────────────────────────────┤
│ Layer 1: Data (K线)                                        │
│ - 行情: OHLCV                                              │
│ - 均线: MA5/10/20/60                                      │
│ - 历史: 2024-01-02 to 2026-03-06                          │
└─────────────────────────────────────────────────────────────┘
```

## Tables

| Table | Description |
|-------|-------------|
| `hk_daily_kline` | K线数据 (2.66M records) |
| `hk_stock_scores` | 评分指标 (Layer 2) |
| `hk_stock_signals` | 策略信号 (Layer 3) |

## Functions

| Function | Description |
|----------|-------------|
| `calculate_hk_indicators(symbol, date)` | 计算技术指标 |
| `generate_hk_signals(date)` | 生成股神策略信号 |

## Current Signals (2026-03-06)

| Symbol | Close | Signal | Floor | Confidence | Trend | Rating |
|--------|-------|--------|-------|------------|-------|--------|
| 9618.HK | 106.6 | 买入 | 3F | 60% | 站上均线 | B |
| 0700.HK | 519 | 观望 | 0F | 50% | 站上均线 | B |
| 9988.HK | 130.7 | 观望 | 1F | 30% | 跌破均线 | D |
| 3690.HK | 76.85 | 观望 | 1F | 30% | 跌破均线 | D |
| 1810.HK | 33.42 | 清仓 | 0F | 70% | 跌破均线 | D |

## 楼层策略

| Floor | Condition | Action |
|-------|-----------|--------|
| 1F | 底部区域 | 观望 |
| 3F | 站上均线+放量 | 买入 (30%) |
| 5F | 均线多头 | 持有 |
| 6F | 目标位 | 止盈 |

## Usage

```sql
-- 计算单只股票指标
SELECT calculate_hk_indicators('0700.HK', '2026-03-06');

-- 生成当日信号
SELECT generate_hk_signals('2026-03-06');

-- 查看信号
SELECT * FROM hk_stock_signals WHERE signal_date = '2026-03-06';
```
