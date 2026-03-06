#!/bin/bash
# FinPaw 进度检查脚本
# 每10分钟检查一次，如有进展则记录，无进展则触发 Codex 继续写

FINPAW_DIR="$HOME/.openclaw/workspace/FinPaw"
LOG_FILE="$HOME/.openclaw/workspace/memory/2026-03/finpaw-cron.log"
LAST_COMMIT_FILE="$HOME/.openclaw/workspace/memory/2026-03/finpaw-last-commit.txt"

cd "$FINPAW_DIR" || exit 1

# 获取当前最新 commit
CURRENT_COMMIT=$(git log -1 --format="%H" 2>/dev/null)
CURRENT_DATE=$(date "+%Y-%m-%d %H:%M:%S")

if [ -f "$LAST_COMMIT_FILE" ]; then
    LAST_COMMIT=$(cat "$LAST_COMMIT_FILE")
else
    LAST_COMMIT=""
fi

echo "[$CURRENT_DATE] Checking FinPaw..." >> "$LOG_FILE"

if [ "$CURRENT_COMMIT" != "$LAST_COMMIT" ] && [ -n "$LAST_COMMIT" ]; then
    # 有新进展
    echo "[$CURRENT_DATE] ✅ FinPaw有新进展: $CURRENT_COMMIT" >> "$LOG_FILE"
    echo "$CURRENT_COMMIT" > "$LAST_COMMIT_FILE"
    
    # 更新每日日志
    echo "### FinPaw进展 ($CURRENT_DATE)
- 新Commit: $CURRENT_COMMIT
" >> "$HOME/.openclaw/workspace/memory/2026-03/2026-03-04.md"
    
    echo "✅ 有进展: $CURRENT_COMMIT"
else
    # 无进展，触发 Codex
    echo "[$CURRENT_DATE] ⚠️ 无进展，触发 Codex 继续写..." >> "$LOG_FILE"
    echo "$CURRENT_COMMIT" > "$LAST_COMMIT_FILE"
    
    # 记录需要继续写
    echo "### Codex待执行 ($CURRENT_DATE)
- 原因: 10分钟无进展
- 上次Commit: $LAST_COMMIT
" >> "$HOME/.openclaw/workspace/memory/2026-03/2026-03-04.md"
    
    echo "⚠️ 无进展，触发 Codex"
    
    # 实际触发 Codex
    cd "$FINPAW_DIR"
    codex --yolo exec '继续实现FinPaw项目。使用SPEC驱动方式开发。

优先实现:
- skills/news/ 新闻聚合模块
- memory/experience/ 经验回放模块
- agents/trader/ 完整交易Agent

完成后commit。' > /tmp/codex-finfaw.log 2>&1 &
    
    echo "Codex started in background" >> "$LOG_FILE"
fi
