#!/usr/bin/env python3
"""
Fetch Shenzhen Stock K-Line Data from Yahoo Finance
Similar to the Shanghai stock fetch script
"""

import requests
import time
import psycopg2
from datetime import datetime, timedelta
import concurrent.futures
import sys

# Config
DB_CONFIG = {
    "host": "localhost",
    "database": "stocks",
    "user": "allisonuaeliu"
}

BATCH_SIZE = 50
DELAY = 0.3
MAX_WORKERS = 10

def get_shenzhen_stocks():
    """Get list of Shenzhen stock codes from database"""
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("SELECT symbol FROM stocks WHERE symbol LIKE 'sz%' ORDER BY symbol")
    stocks = [row[0] for row in cur.fetchall()]
    cur.close()
    conn.close()
    return stocks

def fetch_kline_yahoo(symbol, period="2y"):
    """Fetch K-line data from Yahoo Finance"""
    # Convert sz000001 to 000001.SZ format
    code = symbol.replace('sz', '') + '.SZ'
    
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{code}'
    params = {
        'period1': int((datetime.now() - timedelta(days=730)).timestamp()),  # 2 years
        'period2': int(datetime.now().timestamp()),
        'interval': '1d',
        'events': 'history'
    }
    
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        resp = requests.get(url, params=params, headers=headers, timeout=15)
        
        if resp.status_code == 200:
            data = resp.json()
            
            if 'chart' in data and data['chart'].get('result'):
                result = data['chart']['result'][0]
                
                if 'timestamp' in result and 'indicators' in result:
                    timestamps = result['timestamp']
                    close = result['indicators']['quote'][0]['close']
                    
                    klines = []
                    for i, ts in enumerate(timestamps):
                        if close[i] is not None:
                            klines.append({
                                'date': datetime.fromtimestamp(ts).strftime('%Y-%m-%d'),
                                'close': close[i]
                            })
                    
                    return {
                        'symbol': symbol,
                        'klines': klines
                    }
        
        return None
        
    except Exception as e:
        return None

def save_klines(symbol, klines):
    """Save K-line data to database"""
    if not klines:
        return 0
    
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    saved = 0
    
    try:
        for k in klines:
            cur.execute("""
                INSERT INTO daily_kline (symbol, trade_date, open, high, low, close, volume)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (symbol, trade_date) DO UPDATE SET
                    close = EXCLUDED.close
            """, (
                symbol,
                k['date'],
                k.get('open', k['close']),
                k.get('high', k['close']),
                k.get('low', k['close']),
                k['close'],
                k.get('volume', 0)
            ))
            saved += 1
        
        conn.commit()
        
    except Exception as e:
        conn.rollback()
        
    finally:
        cur.close()
        conn.close()
    
    return saved

def process_stock(symbol):
    """Process a single stock"""
    result = fetch_kline_yahoo(symbol)
    
    if result and result['klines']:
        saved = save_klines(result['symbol'], result['klines'])
        return saved
    return 0

def main():
    print(f"🚀 Starting Shenzhen K-Line Fetch: {datetime.now()}")
    
    # Get Shenzhen stocks
    stocks = get_shenzhen_stocks()
    print(f"📋 Found {len(stocks)} Shenzhen stocks")
    
    # Process in batches
    total_saved = 0
    total_stocks = len(stocks)
    
    for batch_idx in range(0, total_stocks, BATCH_SIZE):
        batch = stocks[batch_idx:batch_idx + BATCH_SIZE]
        
        # Process batch in parallel
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            results = executor.map(process_stock, batch)
            
            for saved in results:
                total_saved += saved
        
        # Progress
        progress = (batch_idx + len(batch)) / total_stocks * 100
        print(f"📊 Progress: {batch_idx + len(batch)}/{total_stocks} ({progress:.1f}%) - Saved: {total_saved}")
        
        # Delay between batches
        time.sleep(DELAY)
    
    print(f"\n🎉 Complete! Total saved: {total_saved}")
    
    # Verify
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("""
        SELECT 
            SUM(CASE WHEN symbol LIKE 'sh%' THEN 1 ELSE 0 END) as shanghai,
            SUM(CASE WHEN symbol LIKE 'sz%' THEN 1 ELSE 0 END) as shenzhen,
            COUNT(DISTINCT symbol) as total_stocks
        FROM daily_kline
    """)
    row = cur.fetchone()
    print(f"📊 Database: Shanghai={row[0]}, Shenzhen={row[1]}, Total={row[2]}")
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
