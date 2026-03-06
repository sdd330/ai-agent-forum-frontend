#!/usr/bin/env python3
"""
获取今日K线并写入数据库
"""

import os
import time
import json
import psycopg2
import requests
from datetime import datetime

# 配置
DB_CONFIG = {
    "host": "localhost",
    "database": "stocks",
    "user": "allisonuaeliu"
}

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

class SinaKline:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'
        })
        self.delay = 2.5
    
    def fetch(self, symbol):
        try:
            url = 'https://quotes.sina.cn/cn/api/json.php/CN_MarketData.getKLineData'
            params = {
                'symbol': symbol,
                'scale': '240',
                'ma': 'no',
                'datalen': '5'  # 最近5天
            }
            
            time.sleep(self.delay)
            
            resp = self.session.get(url, params=params, timeout=20)
            
            if resp.status_code == 200 and resp.text:
                data = resp.json()
                if data and len(data) > 0:
                    # 取最后一天
                    item = data[-1]
                    return {
                        "symbol": symbol,
                        "trade_date": item.get("day", ""),
                        "open": float(item.get("open", 0)),
                        "close": float(item.get("close", 0)),
                        "high": float(item.get("high", 0)),
                        "low": float(item.get("low", 0)),
                        "volume": int(item.get("volume", 0))
                    }
            return None
        except Exception as e:
            return None

def save_to_db(record):
    if not record:
        return False
    
    conn = get_db_connection()
    cur = conn.cursor()
    
    try:
        cur.execute("""
            INSERT INTO daily_kline (symbol, trade_date, open, high, low, close, volume)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (symbol, trade_date) DO UPDATE SET
                open = EXCLUDED.open,
                high = EXCLUDED.high,
                low = EXCLUDED.low,
                close = EXCLUDED.close,
                volume = EXCLUDED.volume
        """, (record['symbol'], record['trade_date'], record['open'], 
              record['high'], record['low'], record['close'], record['volume']))
        conn.commit()
        return True
    except Exception as e:
        return False
    finally:
        cur.close()
        conn.close()

def main():
    print(f"🚀 开始获取今日K线: {datetime.now()}")
    
    # 获取所有股票列表
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT symbol FROM daily_kline ORDER BY symbol")
    stocks = [row[0] for row in cur.fetchall()]
    cur.close()
    conn.close()
    
    print(f"📋 共 {len(stocks)} 只股票")
    
    client = SinaKline()
    success = 0
    fail = 0
    
    for i, symbol in enumerate(stocks):
        if i % 100 == 0:
            print(f"📊 进度: {i}/{len(stocks)}")
        
        record = client.fetch(symbol)
        
        if record and record['trade_date'] == '2026-03-02':
            if save_to_db(record):
                success += 1
            else:
                fail += 1
        else:
            fail += 1
        
        time.sleep(0.1)
    
    print(f"\n✅ 完成! 成功: {success}, 失败: {fail}")
    
    # 验证
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM daily_kline WHERE trade_date = '2026-03-02'")
    count = cur.fetchone()[0]
    cur.close()
    conn.close()
    
    print(f"📊 今日数据: {count} 条")

if __name__ == "__main__":
    main()
