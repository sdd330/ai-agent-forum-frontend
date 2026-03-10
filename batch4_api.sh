#!/bin/bash
# 批量处理脚本 - 使用OpenClaw Browser API

TARGET_ID="40DFA2288DD61B58BF47FEAA0A5047CF"
DB_HOST="localhost"
DB_NAME="stocks"

# 获取symbol列表
SYMBOLS=$(psql -h $DB_HOST -d $DB_NAME -t -c "SELECT symbol FROM stocks WHERE symbol LIKE 'sh%' AND full_name IS NULL ORDER BY symbol LIMIT 200 OFFSET 600" | tr -d ' ' | grep -v '^$' | grep -v '^(')

COUNT=0
TOTAL=0

for SYMBOL in $SYMBOLS; do
    [ -z "$SYMBOL" ] && continue
    
    TOTAL=$((TOTAL + 1))
    CODE=$(echo $SYMBOL | sed 's/sh//')
    
    echo "[$TOTAL] Processing $SYMBOL (code: $CODE)..."
    
    # 导航到页面
    curl -s -X POST "http://127.0.0.1:18800/url" \
        -H "Content-Type: application/json" \
        -d "{\"id\": \"$TARGET_ID\", \"url\": \"http://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE=$CODE\"}" > /dev/null
    
    # 等待页面加载
    sleep 3
    
    # 获取页面内容
    CONTENT=$(curl -s -X POST "http://127.0.0.1:18800/eval" \
        -H "Content-Type: application/json" \
        -d "{\"id\": \"$TARGET_ID\", \"expression\": \"document.body.innerText\"}")
    
    # 解析full_name
    FULL_NAME=$(echo "$CONTENT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    text = d.get('result', {}).get('result', {}).get('value', '')
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if '公司全称' in l and i+1 < len(lines):
            print(lines[i+1].strip())
            break
except:
    print('')
" 2>/dev/null)
    
    if [ -n "$FULL_NAME" ] && [ "$FULL_NAME" != "None" ]; then
        # 解析其他字段
        SHORT_NAME=$(echo "$CONTENT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    text = d.get('result', {}).get('result', {}).get('value', '')
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if '证券简称' in l and '扩位' not in l and i+1 < len(lines):
            print(lines[i+1].strip())
            break
except:
    print('')
" 2>/dev/null)
        
        LISTED_DATE=$(echo "$CONTENT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    text = d.get('result', {}).get('result', {}).get('value', '')
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if '上市日' in l and i+1 < len(lines):
            val = lines[i+1].strip()
            if '/' in val:
                val = val.split('/')[0]
            print(val)
            break
except:
    print('')
" 2>/dev/null)
        
        REG_ADDRESS=$(echo "$CONTENT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    text = d.get('result', {}).get('result', {}).get('value', '')
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if '注册地址' in l and i+1 < len(lines):
            print(lines[i+1].strip())
            break
except:
    print('')
" 2>/dev/null)
        
        LEGAL_PERSON=$(echo "$CONTENT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    text = d.get('result', {}).get('result', {}).get('value', '')
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if '法定代表人' in l and i+1 < len(lines):
            print(lines[i+1].strip())
            break
except:
    print('')
" 2>/dev/null)
        
        INDUSTRY=$(echo "$CONTENT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    text = d.get('result', {}).get('result', {}).get('value', '')
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if '行业分类' in l and i+1 < len(lines):
            print(lines[i+1].strip())
            break
except:
    print('')
" 2>/dev/null)
        
        PROVINCE=$(echo "$CONTENT" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    text = d.get('result', {}).get('result', {}).get('value', '')
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if '所属省/直辖市' in l and i+1 < len(lines):
            print(lines[i+1].strip())
            break
except:
    print('')
" 2>/dev/null)
        
        # 更新数据库
        psql -h $DB_HOST -d $DB_NAME -c "
            UPDATE stocks SET 
                full_name = NULLIF('$FULL_NAME', ''),
                short_name = NULLIF('$SHORT_NAME', ''),
                listed_date = NULLIF('$LISTED_DATE', ''),
                reg_address = NULLIF('$REG_ADDRESS', ''),
                legal_person = NULLIF('$LEGAL_PERSON', ''),
                industry = NULLIF('$INDUSTRY', ''),
                province = NULLIF('$PROVINCE', '')
            WHERE symbol = '$SYMBOL'"
        
        echo "  OK - $SHORT_NAME"
        COUNT=$((COUNT + 1))
    else
        echo "  No data"
    fi
    
    # 每20只报告进度
    if [ $((TOTAL % 20)) -eq 0 ]; then
        echo "=== Progress: $COUNT stocks updated ==="
    fi
    
    sleep 1
done

echo "=== Batch 4 Complete: $COUNT/$TOTAL stocks updated ==="
