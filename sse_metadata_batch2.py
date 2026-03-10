#!/usr/bin/env python3
"""
Process SSE stock metadata using existing Chrome session via CDP.
"""
import os
import sys
import time

import psycopg2
from pychrome import Browser, Tab

# Database connection
conn = psycopg2.connect("postgresql://localhost/stocks")
cur = conn.cursor()

# Get symbols that need processing (offset 200, limit 200)
cur.execute("SELECT symbol FROM stocks WHERE symbol LIKE 'sh%' AND full_name IS NULL ORDER BY symbol LIMIT 200 OFFSET 200")
symbols = [row[0] for row in cur.fetchall()]
print(f"Found {len(symbols)} symbols to process")

# Connect to existing Chrome via CDP
browser = Browser(url="http://127.0.0.1:18800")

def process_stock(symbol):
    company_code = symbol.replace('sh', '')
    url = f"https://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE={company_code}"
    
    try:
        # Create new tab
        tab = browser.new_tab()
        
        # Navigate
        tab.Page.navigate(url=url)
        time.sleep(3)
        
        # Click on 公司信息 tab using JavaScript
        js_click = """
        (function() {
            var elements = document.querySelectorAll('span, div, a');
            for (var el of elements) {
                if (el.textContent && el.textContent.includes('公司信息') && el.click) {
                    el.click();
                    return true;
                }
            }
            return false;
        })()
        """
        tab.Runtime.evaluate(expression=js_click, returnByValue=True)
        time.sleep(2)
        
        # Extract data
        js_extract = """
        (function() {
            var result = {full_name: '', list_date: '', industry: '', province: ''};
            var tables = document.querySelectorAll('table');
            for (var table of tables) {
                var rows = table.querySelectorAll('tr');
                for (var row of rows) {
                    var cells = row.querySelectorAll('td');
                    if (cells.length >= 2) {
                        var label = cells[0].textContent.trim();
                        var value = cells[1].textContent.trim();
                        if (label.includes('公司全称')) {
                            result.full_name = value.split('/')[0].trim();
                        } else if (label.includes('上市日')) {
                            result.list_date = value.split('/')[0].trim();
                        } else if (label.includes('行业分类')) {
                            result.industry = value.split('/')[0].trim();
                        } else if (label.includes('所属省')) {
                            result.province = value.split('/')[0].trim();
                        }
                    }
                }
            }
            return result;
        })()
        """
        result = tab.Runtime.evaluate(expression=js_extract, returnByValue=True)
        company_info = result.get('result', {}).get('value', {})
        
        # Close tab
        browser.close_tab(tab.id)
        
        if company_info.get('full_name'):
            # Update database
            cur.execute("""
                UPDATE stocks 
                SET full_name = %s, list_date = %s, industry = %s, province = %s 
                WHERE symbol = %s
            """, (company_info['full_name'], company_info['list_date'], 
                  company_info['industry'], company_info['province'], symbol))
            conn.commit()
            print(f"✓ {symbol}: {company_info['full_name']} | {company_info['list_date']} | {company_info['industry'][:30]}...")
            return True
        else:
            print(f"✗ {symbol}: No data found")
            return False
            
    except Exception as e:
        print(f"✗ {symbol}: Error - {str(e)}")
        return False

# Process all symbols
processed = 0
for i, symbol in enumerate(symbols):
    success = process_stock(symbol)
    processed += 1
    
    if processed % 20 == 0:
        print(f"\n=== Progress: {processed}/{len(symbols)} ===\n")

print(f"\nDone! Processed {processed} stocks")

cur.close()
conn.close()
