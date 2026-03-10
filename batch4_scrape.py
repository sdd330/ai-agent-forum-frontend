#!/usr/bin/env python3
"""批量获取上海股票公司信息 (第4批: 601-800)"""

import psycopg2
import subprocess
import re
import time
import json

DB_CONFIG = {
    'host': 'localhost',
    'database': 'stocks',
    'user': 'postgres',
    'password': ''
}

def get_symbols():
    """从数据库获取需要处理的股票代码"""
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("""
        SELECT symbol FROM stocks 
        WHERE symbol LIKE 'sh%' AND full_name IS NULL 
        ORDER BY symbol 
        LIMIT 200 OFFSET 600
    """)
    symbols = [row[0] for row in cur.fetchall()]
    cur.close()
    conn.close()
    return symbols

def fetch_company_info(code):
    """使用浏览器获取公司信息"""
    # 提取数字代码
    stock_code = code.replace('sh', '')
    
    # 使用Puppeteer/Playwright或直接用curl+解析API
    # 尝试直接访问上交所API
    url = f"http://query.sse.com.cn/commonQuery.do?jsonCallBack=jsonpCallback&isPagination=true&pageHelp.pageSize=1000&pageHelp.pageNo=1&pageHelp.beginPage=1&pageHelp.cacheSize=1&pageHelp.endPage=5&sqlId=COMMON_SSE_GP_SJTJ_ZSLB_L&product_code={stock_code}"
    
    try:
        result = subprocess.run(
            ['curl', '-s', '-H', 'Referer: http://www.sse.com.cn/', url],
            capture_output=True, text=True, timeout=30
        )
        text = result.stdout
        
        # 解析JSON
        if 'jsonpCallback(' in text:
            json_str = text.replace('jsonpCallback(', '').rstrip(')')
            data = json.loads(json_str)
            
            if data.get('result') and len(data['result']) > 0:
                record = data['result'][0]
                return {
                    'full_name': record.get('product_fullname', ''),
                    'short_name': record.get('product_name', ''),
                    'listed_date': record.get('list_date', ''),
                    'reg_address': record.get('reg_address', ''),
                    'province': record.get('province', ''),
                    'industry': record.get('industry', ''),
                }
    except Exception as e:
        print(f"Error fetching {code}: {e}")
    
    return None

def update_stock(symbol, info):
    """更新数据库"""
    if not info:
        return False
    
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    try:
        cur.execute("""
            UPDATE stocks SET 
                full_name = %s,
                short_name = %s,
                listed_date = %s,
                reg_address = %s,
                province = %s,
                industry = %s
            WHERE symbol = %s
        """, (
            info.get('full_name'),
            info.get('short_name'),
            info.get('listed_date'),
            info.get('reg_address'),
            info.get('province'),
            info.get('industry'),
            symbol
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error updating {symbol}: {e}")
        return False
    finally:
        cur.close()
        conn.close()

def main():
    symbols = get_symbols()
    print(f"Total symbols to process: {len(symbols)}")
    
    count = 0
    for i, symbol in enumerate(symbols):
        print(f"[{i+1}/{len(symbols)}] Processing {symbol}...", end=' ')
        
        info = fetch_company_info(symbol)
        
        if info:
            if update_stock(symbol, info):
                print(f"OK - {info.get('short_name', 'N/A')}")
                count += 1
            else:
                print("Failed to update")
        else:
            print("No data")
        
        # 每20只报告进度
        if (i + 1) % 20 == 0:
            print(f"=== Progress: {count} stocks updated ===")
        
        time.sleep(0.5)  # 礼貌性延迟
    
    print(f"=== Batch 4 Complete: {count}/{len(symbols)} stocks updated ===")

if __name__ == '__main__':
    main()
