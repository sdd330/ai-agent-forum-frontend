#!/usr/bin/env python3
"""
Stock metadata fetcher using OpenClaw browser
Slow and steady - visits one page at a time
"""
import psycopg2
import time
import re

DB_CONN = 'postgresql://localhost/stocks'

def get_db_connection():
    return psycopg2.connect(DB_CONN)

def get_pending_stocks():
    """Get stocks that need metadata"""
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Get Shanghai stocks missing metadata - prioritize ones we don't have
    cur.execute("""
        SELECT symbol FROM stocks 
        WHERE symbol LIKE 'sh%' 
        AND (full_name IS NULL OR full_name = '')
        ORDER BY symbol
        LIMIT 20
    """)
    sh_stocks = [row[0] for row in cur.fetchall()]
    
    # Get Beijing stocks
    cur.execute("""
        SELECT symbol FROM stocks 
        WHERE symbol LIKE 'bj%' 
        AND (full_name IS NULL OR full_name = '')
        ORDER BY symbol
        LIMIT 10
    """)
    bj_stocks = [row[0] for row in cur.fetchall()]
    
    return sh_stocks + bj_stocks

def save_metadata(symbol, data):
    """Save metadata to database"""
    if not data:
        return False
    
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("""
        UPDATE stocks SET 
            full_name = COALESCE(%s, full_name),
            listing_date = %s,
            industry = COALESCE(%s, industry),
            province = COALESCE(%s, province),
            total_shares = %s,
            circ_shares = %s
        WHERE symbol = %s
    """, (
        data.get('full_name'),
        data.get('listing_date'),
        data.get('industry'),
        data.get('province'),
        data.get('total_shares'),
        data.get('circ_shares'),
        symbol
    ))
    conn.commit()
    return cur.rowcount > 0

def main():
    print("=" * 50)
    print("Stock Metadata Fetcher - Browser Automation")
    print("=" * 50)
    print("This will take several hours for all stocks")
    print("Use Ctrl+C to stop")
    print("=" * 50)
    
    # Check pending
    stocks = get_pending_stocks()
    print(f"\nPending stocks: {len(stocks)}")
    
    if not stocks:
        print("All stocks have metadata!")
        return
    
    print(f"First few: {stocks[:5]}")

if __name__ == '__main__':
    main()
