#!/usr/bin/env python3
"""
Fetch ALL Stock K-Line Data from Yahoo Finance
Split into 400 batches
"""

import requests
import time
import psycopg2
from datetime import datetime, timedelta
import concurrent.futures
import json
import os
import sys

# Config
DB_CONFIG = {
    "host": "localhost",
    "database": "stocks",
    "user": "allisonuaeliu"
}

TOTAL_BATCHES = 400
BATCH_SIZE = 20  # 400 * 20 = 8000 stocks
DELAY = 0.5
MAX_WORKERS = 8
PERIOD = "2y"  # 2 years of data

# State file
STATE_FILE = "/tmp/yahoo_fetch_state.json"

def load_state():
    """Load fetch state"""
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    return {"completed_batches": [], "last_batch": -1}

def save_state(state):
    """Save fetch state"""
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def get_all_stocks():
    """Get list of all stock codes from database"""
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("SELECT symbol, market FROM stocks ORDER BY market, symbol")
    stocks = [(row[0], row[1]) for row in cur.fetchall()]
    cur.close()
    conn.close()
    return stocks

def get_yahoo_code(symbol, market):
    """Convert to Yahoo Finance code"""
    code = symbol.replace('sh', '').replace('sz', '').replace('bj', '')
    if market == 'SH':
        return code + '.SS'  # Shanghai
    elif market == 'SZ':
        return code + '.SZ'  # Shenzhen
    elif market == 'BJ':
        return code + '.OB'  # Beijing (often not available)
    return None

def fetch_kline_yahoo(yahoo_code, period=PERIOD):
    """Fetch K-line data from Yahoo Finance"""
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{yahoo_code}'
    params = {
        'period1': int((datetime.now() - timedelta(days=730)).timestamp()),
        'period2': int(datetime.now().timestamp()),
        'interval': '1d',
        'events': 'history'
    }
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}
    
    try:
        resp = requests.get(url, params=params, headers=headers, timeout=20)
        
        if resp.status_code == 200:
            data = resp.json()
            
            if 'chart' in data and data['chart'].get('result'):
                result = data['chart']['result'][0]
                
                if 'timestamp' in result and 'indicators' in result:
                    timestamps = result['timestamp']
                    quote = result['indicators']['quote'][0]
                    
                    klines = []
                    for i, ts in enumerate(timestamps):
                        date_str = datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
                        klines.append({
                            'date': date_str,
                            'open': quote['open'][i],
                            'high': quote['high'][i],
                            'low': quote['low'][i],
                            'close': quote['close'][i],
                            'volume': quote['volume'][i] if 'volume' in quote else 0
                        })
                    
                    return klines
        elif resp.status_code == 429:
            print(f"  ⚠️ Rate limited, waiting...")
            time.sleep(5)
        
    except Exception as e:
        pass
    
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
            if k['close'] is None:
                continue
            cur.execute("""
                INSERT INTO daily_kline (symbol, trade_date, open, high, low, close, volume)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (symbol, trade_date) DO UPDATE SET
                    open = EXCLUDED.open,
                    high = EXCLUDED.high,
                    low = EXCLUDED.low,
                    close = EXCLUDED.close,
                    volume = EXCLUDED.volume,
                    amount = EXCLUDED.amount
            """, (
                symbol,
                k['date'],
                k.get('open') or k['close'],
                k.get('high') or k['close'],
                k.get('low') or k['close'],
                k['close'],
                k.get('volume') or 0
            ))
            saved += 1
        
        conn.commit()
        
    except Exception as e:
        conn.rollback()
        
    finally:
        cur.close()
        conn.close()
    
    return saved

def process_stock(args):
    """Process a single stock"""
    symbol, market = args
    yahoo_code = get_yahoo_code(symbol, market)
    
    if not yahoo_code:
        return 0
    
    klines = fetch_kline_yahoo(yahoo_code)
    
    if klines:
        saved = save_klines(symbol, klines)
        return saved
    return 0

def main():
    print(f"🚀 Yahoo Finance K-Line Fetch: {datetime.now()}")
    print(f"📦 Total batches: {TOTAL_BATCHES}, Batch size: {BATCH_SIZE}")
    
    # Load state
    state = load_state()
    completed = set(state.get("completed_batches", []))
    start_batch = state.get("last_batch", -1) + 1
    
    # Get all stocks
    all_stocks = get_all_stocks()
    print(f"📋 Total stocks: {len(all_stocks)}")
    
    # Calculate batches
    total_needed = (len(all_stocks) + BATCH_SIZE - 1) // BATCH_SIZE
    actual_batches = min(total_needed, TOTAL_BATCHES)
    
    print(f"📊 Will run {actual_batches} batches (0-{actual_batches-1})")
    
    # Run batches
    for batch_idx in range(start_batch, actual_batches):
        if batch_idx in completed:
            continue
        
        start_idx = batch_idx * BATCH_SIZE
        end_idx = min(start_idx + BATCH_SIZE, len(all_stocks))
        batch = all_stocks[start_idx:end_idx]
        
        print(f"\n📦 Batch {batch_idx}/{actual_batches-1}: {start_idx}-{end_idx-1}")
        
        batch_saved = 0
        
        # Process batch in parallel
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            results = executor.map(process_stock, batch)
            
            for saved in results:
                batch_saved += saved
        
        # Save state
        completed.add(batch_idx)
        state["completed_batches"] = list(completed)
        state["last_batch"] = batch_idx
        save_state(state)
        
        print(f"  ✅ Saved: {batch_saved} K-lines")
        
        # Delay between batches
        time.sleep(DELAY)
    
    # Summary
    print(f"\n🎉 Complete!")
    
    # Verify
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(DISTINCT symbol), COUNT(*) FROM daily_kline")
    row = cur.fetchone()
    print(f"📊 DB: {row[0]} stocks, {row[1]} K-lines")
    
    cur.execute("""
        SELECT s.market, COUNT(DISTINCT s.symbol) as total
        FROM stocks s 
        LEFT JOIN daily_kline k ON s.symbol = k.symbol 
        GROUP BY s.market
    """)
    for row in cur.fetchall():
        print(f"  {row[0]}: {row[1]} stocks")
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
