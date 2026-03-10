#!/usr/bin/env python3
"""
使用OpenClaw Browser API批量获取上海股票公司信息
第4批: symbol排序第601-800只
"""

import requests
import psycopg2
import json
import time
import re

DB_CONFIG = {
    'host': 'localhost',
    'database': 'stocks'
}

BROWSER_API = "http://127.0.0.1:18800"

def get_browser_tabs():
    """获取浏览器标签页"""
    try:
        resp = requests.get(f"{BROWSER_API}/json", timeout=5)
        return resp.json()
    except:
        return []

def navigate_to_stock(target_id, code):
    """导航到股票页面"""
    url = f"http://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE={code}"
    try:
        resp = requests.post(
            f"{BROWSER_API}/url",
            json={"id": target_id, "url": url},
            timeout=30
        )
        return resp.json().get('webSocket', {}).get('url', '')
    except Exception as e:
        print(f"Navigation error: {e}")
        return None

def wait_for_element(ws_url, timeout=10):
    """等待页面加载"""
    time.sleep(2)  # 简单等待
    return True

def get_page_content(target_id):
    """获取页面内容"""
    try:
        # 使用CDP获取页面内容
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
        print(f"Content error: {e}")
    return None

def parse_company_info(text):
    """解析公司信息"""
    info = {}
    
    # 公司全称
    match = re.search(r'公司全称\(中/英\)([^\n]+)', text)
    if match:
        info['full_name'] = match.group(1).strip()
    
    # 证券简称
    match = re.search(r'证券简称\s+([^\n]+)', text)
    if match:
        info['short_name'] = match.group(1).strip()
    
    # 上市日
    match = re.search(r'上市日\*\s+([\d\-]+)', text)
    if match:
        info['listed_date'] = match.group(1).strip()
    
    # 注册地址
    match = re.search(r'注册地址\s+([^\n]+)', text)
    if match:
        info['reg_address'] = match.group(1).strip()
    
    # 通讯地址
    match = re.search(r'通讯地址（邮编）\s+([^\n]+)', text)
    if match:
        info['comm_address'] = match.group(1).strip()
    
    # 法定代表人
    match = re.search(r'法定代表人\s+([^\n]+)', text)
    if match:
        info['legal_person'] = match.group(1).strip()
    
    # 董事会秘书
    match = re.search(r'董事会秘书姓名\s+([^\n]+)', text)
    if match:
        info['secretary'] = match.group(1).strip()
    
    # 联系电话
    match = re.search(r'联系电话\s+([^\n]+)', text)
    if match:
        info['phone'] = match.group(1).strip()
    
    # E-mail
    match = re.search(r'E-mail\s+([^\n]+)', text)
    if match:
        info['email'] = match.group(1).strip()
    
    # 行业分类
    match = re.search(r'行业分类\*\*\s+([^\n]+)', text)
    if match:
        info['industry'] = match.group(1).strip()
    
    # 所属省/直辖市
    match = re.search(r'所属省/直辖市\s+([^\n]+)', text)
    if match:
        info['province'] = match.group(1).strip()
    
    return info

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
        print(f"Error updating {symbol}: {e}")
        return False
    finally:
        cur.close()
        conn.close()

def main():
    symbols = get_symbols()
    print(f"Total symbols to process: {len(symbols)}")
    
    # 获取浏览器标签页
    tabs = get_browser_tabs()
    if not tabs:
        print("No browser tabs available")
        return
    
    target_id = tabs[0]['id']
    print(f"Using browser tab: {target_id}")
    
    count = 0
    for i, symbol in enumerate(symbols):
        code = symbol.replace('sh', '')
        print(f"[{i+1}/{len(symbols)}] Processing {symbol} (code: {code})...", end=' ')
        
        # 导航到页面
        navigate_to_stock(target_id, code)
        time.sleep(3)  # 等待页面加载
        
        # 获取页面内容
        text = get_page_content(target_id)
        
        if text:
            info = parse_company_info(text)
            if info.get('full_name'):
                if update_stock(symbol, info):
                    print(f"OK - {info.get('short_name', 'N/A')}")
                    count += 1
                else:
                    print("Update failed")
            else:
                print("No data extracted")
        else:
            print("Failed to get page content")
        
        # 每20只报告进度
        if (i + 1) % 20 == 0:
            print(f"=== Progress: {count} stocks updated ===")
        
        time.sleep(1)  # 礼貌性延迟
    
    print(f"=== Batch 4 Complete: {count}/{len(symbols)} stocks updated ===")

if __name__ == '__main__':
    main()
