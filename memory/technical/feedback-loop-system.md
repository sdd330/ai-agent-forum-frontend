# Feedback Loop System

> Updated: 2026-03-11

## Overview

构建基于香农信息论的反馈循环系统:
- 信号跟踪 (Signal Tracking)
- 仓位管理 (Position Sizing)
- 回测验证 (Backtest Validation)
- 分散度检查 (Diversification)

---

## Database Tables

### 1. signal_backtest
```sql
-- 存储每个信号的预期 vs 实际结果
CREATE TABLE signal_backtest (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20) NOT NULL,
    market VARCHAR(10) NOT NULL, -- 'HK' or 'A'
    signal_date DATE NOT NULL,
    signal VARCHAR(10) NOT NULL,
    confidence NUMERIC(5,2),
    current_price NUMERIC(12,2),
    expected_direction VARCHAR(10),
    target_price NUMERIC(12,2),
    stop_loss NUMERIC(12,2),
    actual_5d_change NUMERIC(10,2),
    actual_result VARCHAR(10),
    is_correct BOOLEAN,
    pnl_percent NUMERIC(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(symbol, signal_date, market)
);
```

### 2. position_recommendations
```sql
-- 仓位推荐
CREATE TABLE position_recommendations (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20) NOT NULL,
    market VARCHAR(10) NOT NULL,
    signal_date DATE NOT NULL,
    confidence NUMERIC(5,2),
    portfolio_value NUMERIC(20,2) DEFAULT 1000000,
    recommended_position_pct NUMERIC(5,2),
    recommended_amount NUMERIC(20,2),
    risk_level VARCHAR(10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## Position Sizing (香农策略)

| Confidence | Position | Risk Level |
|------------|----------|------------|
| >90% | 30% | LOW |
| 70-90% | 20% | MEDIUM |
| 50-70% | 10% | HIGH |
| <50% | 0% | SKIP |

---

## Current Signals (2026-03-10)

### HK Stocks

| Symbol | Signal | Confidence | Position | Risk | Amount |
|--------|--------|------------|----------|------|--------|
| 09618.HK | 持有 | 90% | 30% | LOW | 300,000 |
| 00700.HK | 买入 | 60% | 10% | HIGH | 100,000 |
| 09988.HK | 观望 | 30% | 0% | SKIP | 0 |
| 03690.HK | 观望 | 30% | 0% | SKIP | 0 |
| 01810.HK | 观望 | 30% | 0% | SKIP | 0 |
| 01024.HK | 观望 | 30% | 0% | SKIP | 0 |

---

## Weekly Tasks

### Every Monday
1. Generate signals for HK stocks
2. Record to `signal_backtest`
3. Calculate position sizes
4. Insert to `position_recommendations`

### Every Friday
1. Get actual 5-day prices
2. Calculate `actual_5d_change`
3. Determine `is_correct`
4. Update `signal_backtest`

### Monthly
1. Calculate accuracy by signal type
2. Update confidence priors
3. Rebalance portfolio
4. Check diversification

---

## Query Examples

```sql
-- 查看当前仓位建议
SELECT * FROM position_recommendations WHERE signal_date = '2026-03-10';

-- 查看信号表现
SELECT * FROM v_signal_performance;

-- 查看准确率
SELECT signal, COUNT(*), SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) as correct
FROM signal_backtest GROUP BY signal;
```

---

## Diversification Check

Current HK Portfolio:
- 科技: 100% (过度集中!)

Recommended:
- 港股科技: 30%
- 港股高息(领展/港铁): 20%
- A股消费: 20%
- 黄金: 15%
- 现金: 15%
