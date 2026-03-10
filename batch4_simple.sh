#!/bin/bash
# 使用OpenClaw Browser逐个获取上海股票公司信息

DB_HOST="localhost"
DB_NAME="stocks"

# 获取symbol列表
SYMBOLS=$(psql -h $DB_HOST -d $DB_NAME -t -c "SELECT symbol FROM stocks WHERE symbol LIKE 'sh%' AND full_name IS NULL ORDER BY symbol LIMIT 200 OFFSET 600" | tr -d ' ')

COUNT=0
TOTAL=0

for SYMBOL in $SYMBOLS; do
    [ -z "$SYMBOL" ] && continue
    [ "$SYMBOL" = "(" ] && continue
    
    TOTAL=$((TOTAL + 1))
    
    # 提取数字代码
    CODE=$(echo $SYMBOL | sed 's/sh//')
    
    echo "[$TOTAL] Processing $SYMBOL (code: $CODE)..."
    
    # 使用curl访问上交所页面（使用正确的编码）
    CONTENT=$(curl -s -L -A "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36" \
        -H "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8" \
        -H "Accept-Language: zh-CN,zh;q=0.9,en;q=0.8" \
        "http://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE=$CODE" 2>/dev/null)
    
    if [ $? -ne 0 ]; then
        echo "  Failed to fetch"
        continue
    fi
    
    # 检查是否成功获取页面
    if echo "$CONTENT" | grep -q "公司全称"; then
        # 提取各项信息
        FULL_NAME=$(echo "$CONTENT" | grep -oA1 '>公司全称' | tail -1 | sed 's/<[^>]*>//g' | xargs)
        SHORT_NAME=$(echo "$CONTENT" | grep -oA1 '>证券简称</td>' | tail -1 | sed 's/<[^>]*>//g' | xargs)
        LISTED_DATE=$(echo "$CONTENT" | grep -oA1 '>上市日' | tail -1 | sed 's/<[^>]*>//g' | xargs | grep -o '^[0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}')
        REG_ADDRESS=$(echo "$CONTENT" | grep -oA1 '>注册地址' | tail -1 | sed 's/<[^>]*>//g' | xargs)
        LEGAL_PERSON=$(echo "$CONTENT" | grep -oA1 '>法定代表人' | tail -1 | sed 's/<[^>]*>//g' | xargs)
        PHONE=$(echo "$CONTENT" | grep -oA1 '>联系电话' | tail -1 | sed 's/<[^>]*>//g' | xargs)
        INDUSTRY=$(echo "$CONTENT" | grep -oA1 '>行业分类' | tail -1 | sed 's/<[^>]*>//g' | xargs)
        PROVINCE=$(echo "$CONTENT" | grep -oA1 '>所属省/直辖市' | tail -1 | sed 's/<[^>]*>//g' | xargs)
        
        if [ -n "$FULL_NAME" ]; then
            # 更新数据库
            psql -h $DB_HOST -d $DB_NAME -c "
                UPDATE stocks SET 
                    full_name = NULLIF('$FULL_NAME', ''),
                    short_name = NULLIF('$SHORT_NAME', ''),
                    listed_date = NULLIF('$LISTED_DATE', ''),
                    reg_address = NULLIF('$REG_ADDRESS', ''),
                    legal_person = NULLIF('$LEGAL_PERSON', ''),
                    phone = NULLIF('$PHONE', ''),
                    industry = NULLIF('$INDUSTRY', ''),
                    province = NULLIF('$PROVINCE', '')
                WHERE symbol = '$SYMBOL'"
            
            echo "  OK - $SHORT_NAME"
            COUNT=$((COUNT + 1))
        else
            echo "  No full_name extracted"
        fi
    else
        echo "  Page not loaded correctly"
    fi
    
    # 每20只报告进度
    if [ $((TOTAL % 20)) -eq 0 ]; then
        echo "=== Progress: $COUNT stocks updated ==="
    fi
    
    # 延迟
    sleep 0.5
done

echo "=== Batch 4 Complete: $COUNT/$TOTAL stocks updated ==="
