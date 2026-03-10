#!/usr/bin/env python3
"""
使用OpenClaw Browser API批量获取股票信息
"""

import requests
import json
import time
import psycopg2
import sys

DB_CONFIG = {
    'host': 'localhost',
    'database': 'stocks'
}

BROWSER_API = "http://127.0.0.1:18800"

def get_browser_target():
    """获取浏览器目标"""
    try:
        resp = requests.get(f"{BROWSER_API}/json", timeout=5)
        tabs = resp.json()
        if tabs:
            return tabs[0]['id']
    except:
        pass
    return None

def navigate_and_get_content(target_id, code):
    """导航到页面并获取内容"""
    url = f"http://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE={code}"
    
    try:
        # 导航
        requests.post(
            f"{BROWSER_API}/url",
            json={"id": target_id, "url": url},
            timeout=30
        )
        
        time.sleep(3)  # 等待页面加载
        
        # 点击"公司信息"标签
        # 使用CDP点击
        requests.post(
            f"{BROWSER_API}/eval",
            json={
                "id": target_id,
                "expression": """
                    (function() {
                        var tabs = document.querySelectorAll('.tab_item, [class*="tab"], .sse_tab');
                        for(var i=0; i<tabs.length; i++) {
                            if(tabs[i].textContent.includes('公司信息')) {
                                tabs[i].click();
                                return 'clicked';
                            }
                        }
                        return 'not found';
                    })()
                """
            },
            timeout=30
        )
        
        time.sleep(2)
        
        # 获取页面内容
        resp = requests.post(
            f"{BROWSER_API}/eval",
            json={
                "id": target_id,
                "expression": "document.body.innerText"
            },
            timeout=30
        )
        
        result = resp.json()
        if result.get('result', {}).get('result'):
            return result['result']['result']['value']
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
    
    return None

def parse_info(text):
    """解析公司信息"""
    info = {}
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    
    for i, line in enumerate(lines):
        if '公司全称' in line and i+1 < len(lines):
            info['full_name'] = lines[i+1]
        elif '证券简称' in line and i+1 < len(lines) and '扩位' not in line:
            info['short_name'] = lines[i+1]
        elif '上市日' in line and i+1 < len(lines):
            val = lines[i+1]
            if '/' in val:
                val = val.split('/')[0]
            info['listed_date'] = val
        elif '注册地址' in line and i+1 < len(lines):
            info['reg_address'] = lines[i+1]
        elif '通讯地址' in line and i+1 < len(lines):
            info['comm_address'] = lines[i+1]
        elif '法定代表人' in line and i+1 < len(lines):
            info['legal_person'] = lines[i+1]
        elif '董事会秘书' in line and i+1 < len(lines):
            info['secretary'] = lines[i+1]
        elif '联系电话' in line and i+1 < len(lines):
            info['phone'] = lines[i+1]
        elif 'E-mail' in line and i+1 < len(lines):
            info['email'] = lines[i+1]
        elif '行业分类' in line and i+1 < len(lines):
            info['industry'] = lines[i+1]
        elif '所属省/直辖市' in line and i+1 < len(lines):
            info['province'] = lines[i+1]
    
    return info

def update_stock(symbol, info):
    """更新数据库"""
    if not info or not info.get('full_name'):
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
                comm_address = %s,
                legal_person = %s,
                secretary = %s,
                phone = %s,
                email = %s,
                industry = %s,
                province = %s
            WHERE symbol = %s
        """, (
            info.get('full_name'),
            info.get('short_name'),
            info.get('listed_date'),
            info.get('reg_address'),
            info.get('comm_address'),
            info.get('legal_person'),
            info.get('secretary'),
            info.get('phone'),
            info.get('email'),
            info.get('industry'),
            info.get('province'),
            symbol
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"DB Error: {e}", file=sys.stderr)
        return False
    finally:
        cur.close()
        conn.close()

def get_symbols():
    """获取股票列表"""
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

def main():
    symbols = get_symbols()
    print(f"Total: {len(symbols)}")
    
    target_id = get_browser_target()
    if not target_id:
        print("No browser available")
        return
    
    print(f"Using browser: {target_id}")
    
    count = 0
    for i, symbol in enumerate(symbols):
        code = symbol.replace('sh', '')
        print(f"[{i+1}/{len(symbols)}] {symbol}...", end=' ')
        
        text = navigate_and_get_content(target_id, code)
        
        if text:
            info = parse_info(text)
            if info.get('full_name'):
                if update_stock(symbol, info):
                    print(f"OK - {info.get('short_name', '')}")
                    count += 1
                else:
                    print("DB failed")
            else:
                print("No data")
        else:
            print("Failed")
        
        if (i + 1) % 20 == 0:
            print(f"=== Progress: {count} ===")
    
    print(f"=== Done: {count}/{len(symbols)} ===")

if __name__ == '__main__':
    main()
