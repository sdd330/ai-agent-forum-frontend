# HEARTBEAT.md - Heartbeat Checklist

> Periodic checks — keep it brief to save tokens

---

## Frequency
- Rotate one check every 2–4 hours
- Stay silent at night (23:00–08:00)

## Daily Tasks (Daily Must-Do)

### 1. Google News RSS Collection (Primary)
- [x] Fetch Google News RSS daily
- [x] Topics: AI, Frontend, Remote Sensing, Tech
- [x] Script: ~/.openclaw/workspace/scripts/google_news_rss.py
- [x] Save to: ~/Documents/sdd330/01-Daily/2026/Google-News-YYYY-MM-DD.md

### 2. Knowledge Base Update
- [ ] Update AI/Directory/AI-Personalities-Directory.md
- [ ] Update Frontend/Directory/Frontend-Personalities-Directory.md
- [ ] Update Backend/Directory/Backend-Personalities-Directory.md
- [ ] Update News/Directory/News-Personalities-Directory.md
- [ ] Update tags and dictionaries if new topics found

### 3. Daily Log
- [ ] Record work in `memory/sessions/2026-03/`
- [ ] Update daily summary

### 4. Stocks K-Line Analysis (Weekly)
- [ ] Fetch latest A-share K-lines via Sina API
- [ ] Compare actual vs media-reported performance
- [ ] Update: ~/Documents/sdd330/08-Knowledge-Base/Stocks/Kline/kline-analysis-YYYY-MM.md

### 5. 股神策略每日跟踪 (每日)
- [ ] 跑股神策略 (3F/5F)
- [ ] 跑黄金比例 (2F/6F)
- [ ] 生成Top10对比
- [ ] 更新飞书文档

---

## X Accounts to Fetch

### AI News
- @sama, @elonmusk, @steipete, @AndrewYNg

### Frontend News
- @jarredsumner, @boshen_c, @cpojer, @youyuxi, @lifesinger, @ruanyf, @taylordotcat

### Backend News
- @javarevisited, @mario_casari, @starbuxman, @ashishps_1, @kelseyhightower

### News (Chinese/Tech)
- @ruanyf, @googdev, @liuk123456789

---

## Periodic Checks (Rotate)

### Email
- Check unread important emails

### Calendar
- Review events in the next 24–48 hours

### Weather
- Check for weather changes (if going out)

### Memory Maintenance
- Review memory/ directory
- Update MEMORY.md with long-term notes
- Remove stale information

---

## Current State
- Created: 2026-02-15 08:33 GMT+4
- Updated: 2026-03-01 16:14 GMT+4
- User: Yang Leijun
- Vault: ~/Documents/sdd330

---

## ⚠️ X/Twitter Info Collection - DEPRECATED

X/Twitter fetch is permanently removed:
- **Nitter** - Blocked by Cloudflare
- **Camofox** - Removed
- **x-tweet-fetcher** - Removed
- **NEW Primary**: Google News RSS ✅ Working
- **Secondary**: Hacker News (news.ycombinator.com) ✅ Working

### Google News RSS Usage
```bash
python3 ~/.openclaw/workspace/scripts/google_news_rss.py ai
python3 ~/.openclaw/workspace/scripts/google_news_rss.py frontend
python3 ~/.openclaw/workspace/scripts/google_news_rss.py remote_sensing
```

### Example RSS Queries
- AI: `AI OR LLM OR GPT OR Claude`
- Frontend: `JavaScript OR TypeScript OR React`
- Remote Sensing: `remote sensing site:sciencedirect.com`

---

*Keep it concise — avoid over-notifying*

---

## Current State
- Updated: 2026-03-06 17:50 GMT+4

---

## Today's Completed (2026-03-10)

✅ K-Line Data: 3738 stocks (1.86M records) via Yahoo Finance
✅ Stock Scoring: B级79, C级3512, D级3551
✅ Stock Indicators: score/rating/direction/energy/floor updated
✅ Knowledge Base: quant-investment-architecture.md added
