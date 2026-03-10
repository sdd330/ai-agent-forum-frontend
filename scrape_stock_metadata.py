#!/usr/bin/env python3
"""
Stock metadata scraper for Shanghai and Beijing exchanges
Slow and steady - visits one page at a time
"""

import psycopg2
import time
import re
import subprocess
import json

DB_CONN = 'postgresql://localhost/stocks'

def get_db_connection():
    return psycopg2.connect(DB_CONN)

def get_pending_stocks():
    """Get stocks that need metadata"""
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Get Shanghai stocks missing metadata
    cur.execute("""
        SELECT symbol FROM stocks 
        WHERE (symbol LIKE 'sh%' OR symbol LIKE 'bj%')
        AND (industry IS NULL OR industry = '')
        ORDER BY symbol
        LIMIT 100
    """)
    return [row[0] for row in cur.fetchall()]

def navigate_to_stock(symbol):
    """Use pinchtab to navigate to stock page"""
    if symbol.startswith('sh'):
        code = symbol.replace('sh', '')
        url = f"https://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE={code}"
    elif symbol.startswith('bj'):
        code = symbol.replace('bj', '')
        url = f"https://www.bse.cn/products/neeq_listed_companies/general_information.html?companyCode={code}"
    else:
        return None
    
    # Use curl to fetch page
    cmd = f'curl -s "{url}" -H "User-Agent: Mozilla/5.0"'
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
    return result.text

def parse_shanghai_page(html, symbol):
    """Parse Shanghai stock page"""
    data = {'symbol': symbol}
    
    # Try to extract company name
    match = re.search(r'公司全称[：:]\s*([^<\n]+)', html)
    if match:
        data['full_name'] = match.group(1).strip()
    
    # Listing date
    match = re.search(r'上市日期[：:]\s*(\d{4}-\d{2}-\d{2})', html)
    if match:
        data['listing_date'] = match.group(1)
    
    # Total shares
    match = re.search(r'总股本[：:]\s*([\d,\.]+)', html)
    if match:
        data['total_shares'] = float(match.group(1).replace(',', ''))
    
    # Circulating shares
    match = re.search(r'流通股本[：:]\s*([\d,\.]+)', html)
    if match:
        data['circ_shares'] = float(match.group(1).replace(',', ''))
    
    # Industry
    match = re.search(r'所属行业[：:]\s*([^<\n]+)', html)
    if match:
        data['industry'] = match.group(1).strip()
    
    return data

def parse_beijing_page(html, symbol):
    """Parse Beijing stock page"""
    return parse_shanghai_page(html, symbol)  # Same format

def save_to_db(data):
    """Save metadata to database"""
    if not data or 'symbol' not in data:
        return False
    
    conn = get_db_connection()
    cur = conn.cursor()
    
    fields = []
    values = []
    placeholders = []
    
    for key, val in data.items():
        if val is not None and key != 'symbol':
            fields.append(key)
            values.append(val)
            placeholders.append('%s')
    
    if not fields:
        return False
    
    values.append(data['symbol'])
    query = f"""
        UPDATE stocks SET 
            {', '.join([f'{k} = %s' for k in fields])}
        WHERE symbol = %s
    """
    
    try:
        cur.execute(query, values)
        conn.commit()
        return cur.rowcount > 0
    except Exception as e:
        print(f"Error saving {data['symbol']}: {e}")
        return False

def main():
    print("Stock Metadata Scraper - Starting...")
    print("This will run slowly to be gentle on the servers")
    
    count = 0
    while True:
        stocks = get_pending_stocks()
        if not stocks:
            print("No more stocks to process!")
            break
        
        print(f"\nPending: {len(stocks)} stocks")
        
        for symbol in stocks[:10]:  # Process 10 at a time
            print(f"Processing {symbol}...", end=" ")
            try:
                html = navigate_to_stock(symbol)
                if symbol.startswith('sh'):
                    data = parse_shanghai_page(html, symbol)
                else:
                    data = parse_beijing_page(html, symbol)
                
                if data and len(data) > 1:
                    if save_to_db(data):
                        print("✓ Saved")
                    else:
                        print("✗ No data")
                else:
                    print("✗ Empty")
            except Exception as e:
                print(f"✗ Error: {e}")
            
            time.sleep(2)  # Be gentle - 2 second delay
        
        count += 10
        print(f"Processed {count} stocks total...")
        
        # Check progress
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM stocks WHERE (symbol LIKE 'sh%' OR symbol LIKE 'bj%') AND (industry IS NULL OR industry = '')")
        remaining = cur.fetchone()[0]
        print(f"Remaining: {remaining}")

if __name__ == '__main__':
    main()
