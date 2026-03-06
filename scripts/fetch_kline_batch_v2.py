#!/usr/bin/env python3
"""
批量获取 K 线数据 - 直接使用 Sina API
分成 200 个批次，慢慢拉取避免被限流
"""

import os
import sys
import time
import json
import psycopg2
import requests
from datetime import datetime, timedelta

# 配置
DB_CONFIG = {
    "host": "localhost",
    "database": "stocks",
    "user": "allisonuaeliu"
}

BATCH_SIZE = 12  # 2307 / 200 ≈ 11.5, 用12
DELAY_BETWEEN_BATCHES = 3  # 批次间延迟3秒
DELAY_BETWEEN_CALLS = 0.3  # 每次API调用间隔0.3秒

class SinaKline:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
    
    def fetch(self, symbol, days=5):
        try:
            url = 'https://quotes.sina.cn/cn/api/json.php/CN_MarketData.getKLineData'
            params = {
                'symbol': symbol,
                'scale': '240',
                'ma': 'no',
                'datalen': str(days)
            }
            
            resp = self.session.get(url, params=params, timeout=20)
            
            if resp.status_code == 200 and resp.text:
                data = resp.json()
                if data and len(data) > 0:
                    return data
            return None
            
        except Exception as e:
            print(f"  ❌ {symbol}: {e}")
            return None

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

def get_stock_list():
    """获取股票列表"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT symbol 
        FROM daily_kline 
        WHERE symbol NOT LIKE 'sh000%' AND symbol NOT LIKE 'sz399%'
        GROUP BY symbol 
        ORDER BY symbol
    """)
    stocks = [row[0] for row in cur.fetchall()]
    cur.close()
    conn.close()
    return stocks

def save_kline_data(symbol, data):
    """保存K线数据到数据库"""
    if not data:
        return 0
    
    conn = get_db_connection()
    cur = conn.cursor()
    saved = 0
    
    try:
        for item in data:
            trade_date = item.get('day', '').split()[0]  # 取日期部分
            if not trade_date:
                continue
                
            cur.execute("""
                INSERT INTO daily_kline (symbol, trade_date, open, high, low, close, volume)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (symbol, trade_date) DO UPDATE SET
                    open = EXCLUDED.open,
                    high = EXCLUDED.high,
                    low = EXCLUDED.low,
                    close = EXCLUDED.close,
                    volume = EXCLUDED.volume
            """, (
                symbol,
                trade_date,
                float(item.get('open', 0)),
                float(item.get('high', 0)),
                float(item.get('low', 0)),
                float(item.get('close', 0)),
                int(item.get('volume', 0))
            ))
            saved += 1
        
        conn.commit()
        
    except Exception as e:
        print(f"  ❌ 保存失败 {symbol}: {e}")
        conn.rollback()
    finally:
        cur.close()
        conn.close()
    
    return saved

def main():
    print(f"🚀 启动批量获取 K 线: {datetime.now()}")
    print(f"📊 目标: ~2300 只股票, 分成 200 批次")
    print(f"⏱️  预计时间: ~{2300 * 0.3 / 60:.1f} 分钟\n")
    
    # 获取股票列表
    stocks = get_stock_list()
    print(f"📋 共 {len(stocks)} 只股票\n")
    
    # 初始化 Sina API
    sina = SinaKline()
    
    # 分成批次
    batches = [stocks[i:i+BATCH_SIZE] for i in range(0, len(stocks), BATCH_SIZE)]
    
    total_saved = 0
    total_batches = len(batches)
    errors = 0
    
    for batch_idx, batch in enumerate(batches):
        batch_num = batch_idx + 1
        
        # 每20个批次打印进度
        if batch_num % 20 == 0 or batch_num == 1:
            elapsed = batch_num * BATCH_SIZE * DELAY_BETWEEN_CALLS
            print(f"📊 批次 {batch_num}/{total_batches} ({batch_num*100//total_batches}%) - 已运行 {elapsed/60:.1f}分钟")
        
        # 获取批次数据
        for symbol in batch:
            data = sina.fetch(symbol, days=5)
            
            if data:
                saved = save_kline_data(symbol, data)
                total_saved += saved
            else:
                errors += 1
            
            time.sleep(DELAY_BETWEEN_CALLS)
        
        # 批次间延迟
        time.sleep(DELAY_BETWEEN_BATCHES)
        
        # 每50个批次汇报一次
        if batch_num % 50 == 0:
            print(f"  ✅ 已处理 {batch_num} 批次, 保存 {total_saved} 条记录, 错误 {errors}")
    
    print(f"\n🎉 完成! 共保存 {total_saved} 条记录, 错误 {errors}")
    
    # 验证最新数据
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT MAX(trade_date) as latest, COUNT(DISTINCT symbol) as stocks
        FROM daily_kline 
    """)
    row = cur.fetchone()
    print(f"📊 最新日期: {row[0]}, 覆盖股票: {row[1]}")
    
    # 按日期统计
    cur.execute("""
        SELECT trade_date, COUNT(*) as cnt 
        FROM daily_kline 
        WHERE trade_date >= '2026-03-01'
        GROUP BY trade_date 
        ORDER BY trade_date DESC
    """)
    print("\n📈 最近日期分布:")
    for row in cur.fetchall():
        print(f"   {row[0]}: {row[1]} 条")
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
