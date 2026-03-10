#!/usr/bin/env python3
"""
Stock metadata fetcher - Batch version
Run with batch number: python fetch_batch.py 1
"""
import psycopg2
import sys
import time
import subprocess
import json

DB_CONN = 'postgresql://localhost/stocks'
BATCH_SIZE = 10  # 10 stocks per batch

def get_db_connection():
    return psycopg2.connect(DB_CONN)

def get_stocks_for_batch(batch_num):
    """Get stocks for specific batch"""
    conn = get_db_connection()
    cur = conn.cursor()
    
    offset = (batch_num - 1) * BATCH_SIZE
    
    cur.execute(f"""
        SELECT symbol FROM stocks 
        WHERE symbol LIKE 'sh%' 
        AND (full_name IS NULL OR full_name = '')
        ORDER BY symbol
        LIMIT {BATCH_SIZE} OFFSET {offset}
    """)
    
    return [row[0] for row in cur.fetchall()]

def fetch_and_save(symbol):
    """Fetch metadata for one stock via MCP or browser"""
    code = symbol.replace('sh', '').replace('bj', '')
    
    # Try MCP first
    try:
        result = subprocess.run(
            ['mcporter', 'call', 'sinafinance.cnCompanyBasicInfo', f'symbol={symbol}'],
            capture_output=True, text=True, timeout=30
        )
        data = json.loads(result.stdout)
        metadata = data.get('result', {}).get('data', {})
        
        if metadata:
            full_name = metadata.get('CorpName')
            ipo_date = metadata.get('ipoDate')
            industry_list = metadata.get('Industry', [])
            industry = industry_list[0].get('name', '') if industry_list else ''
            
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("""
                UPDATE stocks SET 
                    full_name = COALESCE(%s, full_name),
                    listing_date = %s,
                    industry = COALESCE(%s, industry)
                WHERE symbol = %s
            """, (full_name, ipo_date, industry, symbol))
            conn.commit()
            return True
    except:
        pass
    
    return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python fetch_batch.py <batch_number>")
        print(f"Each batch processes {BATCH_SIZE} stocks")
        sys.exit(1)
    
    batch_num = int(sys.argv[1])
    stocks = get_stocks_for_batch(batch_num)
    
    if not stocks:
        print(f"Batch {batch_num}: No more stocks to process!")
        sys.exit(0)
    
    print(f"Batch {batch_num}: Processing {len(stocks)} stocks...")
    
    success = 0
    for i, symbol in enumerate(stocks):
        print(f"  [{i+1}/{len(stocks)}] {symbol}", end=" ")
        if fetch_and_save(symbol):
            print("✓")
            success += 1
        else:
            print("✗ (MCP failed)")
        time.sleep(1)
    
    print(f"\nBatch {batch_num} complete: {success}/{len(stocks)} success")

if __name__ == '__main__':
    main()
