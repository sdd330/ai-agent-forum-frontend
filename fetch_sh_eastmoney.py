#!/usr/bin/env python3
"""
Batch fetch Shanghai stock metadata from East Money API
"""
import psycopg2
import requests
import time
import json

DB_CONN = 'postgresql://localhost/stocks'

def get_db_connection():
    return psycopg2.connect(DB_CONN)

def get_pending_stocks(limit=50):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(f"""
        SELECT symbol FROM stocks 
        WHERE symbol LIKE 'sh%' 
        AND (full_name IS NULL OR full_name = '')
        ORDER BY symbol
        LIMIT {limit}
    """)
    return [row[0] for row in cur.fetchall()]

def fetch_company_info(symbol):
    """Fetch company info from East Money API"""
    code = symbol.replace('sh', '')
    
    url = "https://emweb.securities.eastmoney.com/PC_HSF10/CompanySurvey/PageAjax"
    params = {'code': f'SH{code}'}
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'https://emweb.securities.eastmoney.com/'
    }
    
    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        data = r.json()
        
        jbzl = data.get('jbzl', [])
        if jbzl:
            info = jbzl[0]
            return {
                'full_name': info.get('ORG_NAME'),
                'industry': info.get('INDUSTRYCSRC1'),
                'province': info.get('PROVINCE'),
                'listing_date': None,  # Need another API for this
            }
    except Exception as e:
        print(f"Error fetching {symbol}: {e}")
    
    return None

def save_metadata(symbol, data):
    if not data:
        return False
    
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("""
        UPDATE stocks SET 
            full_name = COALESCE(%s, full_name),
            industry = COALESCE(%s, industry),
            province = COALESCE(%s, province)
        WHERE symbol = %s
    """, (
        data.get('full_name'),
        data.get('industry'),
        data.get('province'),
        symbol
    ))
    conn.commit()
    return cur.rowcount > 0

def main():
    print("=" * 50)
    print("Shanghai Stock Metadata Fetcher - East Money API")
    print("=" * 50)
    
    total_processed = 0
    batch = 0
    
    while True:
        stocks = get_pending_stocks(50)
        if not stocks:
            print("\n✓ All done!")
            break
        
        batch += 1
        print(f"\nBatch {batch}: Processing {len(stocks)} stocks...")
        
        for i, symbol in enumerate(stocks):
            print(f"  [{i+1}/{len(stocks)}] {symbol}", end=" ")
            
            data = fetch_company_info(symbol)
            if data and data.get('full_name'):
                if save_metadata(symbol, data):
                    print(f"✓ {data.get('full_name', '')[:20]}")
                else:
                    print("✗ save failed")
            else:
                print("✗ fetch failed")
            
            time.sleep(0.5)  # Rate limit
        
        total_processed += len(stocks)
        
        # Progress check
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM stocks WHERE symbol LIKE 'sh%' AND (full_name IS NULL OR full_name = '')")
        remaining = cur.fetchone()[0]
        print(f"\nProgress: {total_processed} processed, {remaining} remaining")

if __name__ == '__main__':
    main()
