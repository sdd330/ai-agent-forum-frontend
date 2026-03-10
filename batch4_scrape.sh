#!/bin/bash
# 批量获取上海股票公司信息 (第4批: 601-800)

DB_HOST="localhost"
DB_NAME="stocks"

# 获取symbol列表
SYMBOLS=$(psql -h $DB_HOST -d $DB_NAME -t -c "SELECT symbol FROM stocks WHERE symbol LIKE 'sh%' AND full_name IS NULL ORDER BY symbol LIMIT 200 OFFSET 600")

COUNT=0
TOTAL=0

for SYMBOL in $SYMBOLS; do
    SYMBOL=$(echo $SYMBOL | tr -d ' ')
    [ -z "$SYMBOL" ] && continue
    
    TOTAL=$((TOTAL + 1))
    
    # 从symbol提取数字部分 (sh603100 -> 603100)
    CODE=$(echo $SYMBOL | sed 's/sh//')
    
    echo "Processing $SYMBOL (code: $CODE)..."
    
    # 使用curl获取页面内容
    CONTENT=$(curl -s "http://www.sse.com.cn/assortment/stock/list/info/company/index.shtml?COMPANY_CODE=$CODE" 2>/dev/null)
    
    if [ $? -ne 0 ]; then
        echo "Failed to fetch $SYMBOL"
        continue
    fi
    
    # 提取公司全称
    FULL_NAME=$(echo "$CONTENT" | grep -oP '(?<=公司全称\(中/英\))[^\<]+' | head -1 | xargs)
    
    # 提取证券简称
    SHORT_NAME=$(echo "$CONTENT" | grep -oP '(?<=证券简称\s*)[^\<]+' | head -1 | xargs)
    
    # 提取上市日期
    LISTED_DATE=$(echo "$CONTENT" | grep -oP '(?<=上市日\*\s*)[\d\-]+' | head -1 | xargs)
    
    # 提取注册地址
    REG_ADDRESS=$(echo "$CONTENT" | grep -oP '(?<=注册地址\s*)[^\<]+' | head -1 | xargs)
    
    # 提取通讯地址
    COMM_ADDRESS=$(echo "$CONTENT" | grep -oP '(?<=通讯地址（邮编）\s*)[^\<]+' | head -1 | xargs)
    
    # 提取法定代表人
    LEGAL_PERSON=$(echo "$CONTENT" | grep -oP '(?<=法定代表人\s*)[^\<]+' | head -1 | xargs)
    
    # 提取董事会秘书
    SECRETARY=$(echo "$CONTENT" | grep -oP '(?<=董事会秘书姓名\s*)[^\<]+' | head -1 | xargs)
    
    # 提取联系电话
    PHONE=$(echo "$CONTENT" | grep -oP '(?<=联系电话\s*)[^\<]+' | head -1 | xargs)
    
    # 提取邮箱
    EMAIL=$(echo "$CONTENT" | grep -oP '(?<=E-mail\s*)[^\<]+' | head -1 | xargs)
    
    # 提取行业分类
    INDUSTRY=$(echo "$CONTENT" | grep -oP '(?<=行业分类\*\*\s*)[^\<]+' | head -1 | xargs)
    
    # 提取所属省/直辖市
    PROVINCE=$(echo "$CONTENT" | grep -oP '(?<=所属省/直辖市\s*)[^\<]+' | head -1 | xargs)
    
    # 输出提取到的信息
    echo "  Full Name: $FULL_NAME"
    echo "  Short Name: $SHORT_NAME"
    echo "  Listed Date: $LISTED_DATE"
    echo "  Legal Person: $LEGAL_PERSON"
    echo "  Industry: $INDUSTRY"
    
    # 更新数据库
    if [ -n "$FULL_NAME" ]; then
        psql -h $DB_HOST -d $DB_NAME -c "
            UPDATE stocks SET 
                full_name = NULLIF('$FULL_NAME', ''),
                short_name = NULLIF('$SHORT_NAME', ''),
                listed_date = NULLIF('$LISTED_DATE', ''),
                reg_address = NULLIF('$REG_ADDRESS', ''),
                comm_address = NULLIF('$COMM_ADDRESS', ''),
                legal_person = NULLIF('$LEGAL_PERSON', ''),
                secretary = NULLIF('$SECRETARY', ''),
                phone = NULLIF('$PHONE', ''),
                email = NULLIF('$EMAIL', ''),
                industry = NULLIF('$INDUSTRY', ''),
                province = NULLIF('$PROVINCE', '')
            WHERE symbol = '$SYMBOL'"
        
        COUNT=$((COUNT + 1))
        
        # 每20只报告进度
        if [ $((COUNT % 20)) -eq 0 ]; then
            echo "=== Progress: $COUNT stocks updated ==="
        fi
    fi
    
    # 礼貌性延迟
    sleep 1
done

echo "=== Batch 4 Complete: $COUNT/$TOTAL stocks updated ==="
