#!/usr/bin/env python3
"""
Fetch Shanghai stock metadata via SinaFinance MCP
Slow and steady - processes in batches
"""
import psycopg2
import subprocess
import json
import time
import sys

DB_CONN = 'postgresql://localhost/stocks'

def get_db_connection():
    return psycopg2.connect(DB_CONN)

def get_pending_symbols():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT symbol FROM stocks WHERE symbol LIKE 'sh%' AND (industry IS NULL OR industry = '') ORDER BY symbol LIMIT 50")
    return [row[0] for row in cur.fetchall()]

def fetch_metadata(symbol):
    try:
        result = subprocess.run(
            ['mcporter', 'call', 'sinafinance.cnCompanyBasicInfo', f'symbol={symbol}'],
            capture_output=True, text=True, timeout=30
        )
        data = json.loads(result.stdout)
        return data.get('result', {}).get('data', {})
    except Exception as e:
        print(f"Error fetching {symbol}: {e}", file=sys.stderr)
        return {}

def save_metadata(symbol, metadata):
    if not metadata:
        return False
    
    conn = get_db_connection()
    cur = conn.cursor()
    
    full_name = metadata.get('CorpName')
    ipo_date = metadata.get('ipoDate')
    
    industry_list = metadata.get('Industry', [])
    if isinstance(industry_list, list) and len(industry_list) > 0:
        industry = industry_list[0].get('name', '')
    else:
        industry = ''
    
    cur.execute("""
        UPDATE stocks SET 
            full_name = COALESCE(%s, full_name),
            listing_date = %s,
            industry = COALESCE(%s, industry)
        WHERE symbol = %s
    """, (full_name, ipo_date, industry, symbol))
    conn.commit()
    return cur.rowcount > 0

def main():
    print("=" * 50)
    print("Shanghai Stock Metadata Fetcher")
    print("=" * 50)
    
    total_processed = 0
    batch = 0
    
    while True:
        symbols = get_pending_symbols()
        if not symbols:
            print("\n✓ All done!")
            break
        
        batch += 1
        print(f"\nBatch {batch}: Processing {len(symbols)} stocks...")
        
        for i, symbol in enumerate(symbols):
            print(f"  [{i+1}/{len(symbols)}] {symbol}", end=" ... ")
            metadata = fetch_metadata(symbol)
            
            if metadata:
                if save_metadata(symbol, metadata):
                    name = metadata.get('CorpName', 'N/A')[:20]
                    print(f"✓ {name}")
                else:
                    print("✗ save failed")
            else:
                print("✗ fetch failed")
            
            time.sleep(0.5)  # Rate limit
        
        total_processed += len(symbols)
        
        # Progress check
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM stocks WHERE symbol LIKE 'sh%' AND (industry IS NULL OR industry = '')")
        remaining = cur.fetchone()[0]
        print(f"\nProgress: {total_processed} processed, {remaining} remaining")

if __name__ == '__main__':
    main()
