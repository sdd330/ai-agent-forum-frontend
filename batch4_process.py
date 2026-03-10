#!/usr/bin/env python3
"""
使用浏览器逐个获取上海股票公司信息并保存到数据库
"""

import psycopg2
import time
import re

DB_CONFIG = {
    'host': 'localhost',
    'database': 'stocks'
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

def parse_company_info(text):
    """从页面文本解析公司信息"""
    info = {}
    
    lines = text.split('\n')
    for i, line in enumerate(lines):
        line = line.strip()
        
        if '公司全称' in line and i+1 < len(lines):
            info['full_name'] = lines[i+1].strip()
        
        if '证券简称' in line and i+1 < len(lines) and '扩位' not in line:
            info['short_name'] = lines[i+1].strip()
        
        if '上市日' in line and i+1 < len(lines):
            info['listed_date'] = lines[i+1].strip().split('/')[0]
        
        if '注册地址' in line and i+1 < len(lines):
            info['reg_address'] = lines[i+1].strip()
        
        if '通讯地址' in line and i+1 < len(lines):
            info['comm_address'] = lines[i+1].strip()
        
        if '法定代表人' in line and i+1 < len(lines):
            info['legal_person'] = lines[i+1].strip()
        
        if '董事会秘书' in line and i+1 < len(lines):
            info['secretary'] = lines[i+1].strip()
        
        if '联系电话' in line and i+1 < len(lines):
            info['phone'] = lines[i+1].strip()
        
        if 'E-mail' in line and i+1 < len(lines):
            info['email'] = lines[i+1].strip()
        
        if '行业分类' in line and i+1 < len(lines):
            info['industry'] = lines[i+1].strip()
        
        if '所属省/直辖市' in line and i+1 < len(lines):
            info['province'] = lines[i+1].strip()
    
    return info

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

# 导出函数供命令行调用
def process_symbol(symbol, browser_target_id):
    """处理单个股票"""
    import requests
    import subprocess
    
    code = symbol.replace('sh', '')
    
    # 使用浏览器API导航
    try:
        # 获取当前tabs
        resp = requests.get("http://127.0.0.1:18800/json", timeout=5)
        tabs = resp.json()
        
        # 使用第一个tab
        if tabs:
            target_id = tabs[0]['id']
            
            # 导航到股票页面
            nav_url = f"http://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE={code}"
            requests.post(
                f"http://127.0.0.1:18800/url",
                json={"id": target_id, "url": nav_url},
                timeout=30
            )
            
            time.sleep(3)  # 等待页面加载
            
            # 获取页面内容
            resp = requests.post(
                f"http://127.0.0.1:18800/eval",
                json={"id": target_id, "expression": "document.body.innerText"},
                timeout=30
            )
            
            result = resp.json()
            if result.get('result', {}).get('result'):
                text = result['result']['result']['value']
                info = parse_company_info(text)
                
                if info.get('full_name'):
                    update_stock(symbol, info)
                    return info.get('short_name', 'OK')
                
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        # 从命令行参数处理
        symbol = sys.argv[1]
        browser_target_id = sys.argv[2] if len(sys.argv) > 2 else None
        result = process_symbol(symbol, browser_target_id)
        print(result if result else "FAILED")
    else:
        # 显示用法
        print("Usage: python batch4_process.py <symbol> [target_id]")
