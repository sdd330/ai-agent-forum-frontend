# MEMORY.md - Long-term Memory

> OpenViking-inspired memory structure (updated 2026-02-19)

---

## Memory Structure

```
memory/
├── user/memories/     # user long-term memories
│   ├── profile.md     # user profile
│   └── projects.md    # project records
├── user/resources/    # knowledge resources
│   └── references.md
├── agent/patterns/   # task patterns
│   └── execution.md
├── agent/learnings/   # agent learnings
│   └── models.md
└── sessions/         # session history
    └── 2026-02/
```

---

## User Info

### Yang Leijun 投资偏好
- **Name**: Yang Leijun
- **Timezone**: GMT+4 (Asia/Dubai)
- **投资风格**: 长期持有，重视基本面
- **核心理念**: 少看日K，多看月线/年线
- **投资禁忌**: NIO不加仓 ⚠️

---

## 投资核心理念 ⭐

### 长期持有
- **少看日K，多看月线/季线/年线**
- **短期预测不可信** — 就像刚认识的承诺
- **长期趋势更靠谱** — 业绩、均线、基本面
- **MA120/250** 半年线/年线是重点

### 股神教训
- 信任需要时间验证
- 谎言会被时间揭穿
- 真诚/真实才能维系

### 我的改进
- ✅ 用MA120/250替代MA5/20
- ✅ 多维度分析 (趋势+动量+量价+波动率)
- ✅ 少做短期预测
- ✅ Google News RSS 精准搜索
- ✅ 市场情绪分析

### 市场情绪工具
- Google News RSS: 精准主题搜索
- Polymarket: 预测市场指标
- sentiment.py: 已实现

### 投资实战教训

#### 股神爬楼比喻 ⭐ (2026-03-04)
- 目标: 6楼 (预期涨幅)
- 试仓: 3F阶段30%
- 体力: 成交量+基本面
- 满仓: 趋势完全确认
- 市场情绪: 如伊朗战争

#### 股神策略代码实现 ✅ (2026-03-04)
- gushen.py: 右侧交易+仓位管理
  - 楼层分析 (1F-6F)
  - 体力(成交量)判断
  - 30%试仓策略
- news.py: 每日新闻+情绪分析
- 拉取2307只A股摸排
- 生成飞书分析报告

#### A股Top推荐 (2026-03-04)
| 排名 | 代码 | 名称 | 价格 | 楼层 | 信号 |
|------|------|------|------|------|------|
| 1 | sh600010 | 包钢股份 | 3.01 | 5F | BUY |
| 2 | sh600017 | 日照港 | 3.23 | 6F | BUY |
| 3 | sh600022 | 济南钢铁 | 1.71 | 5F | BUY |

符合3F以上: 25只

#### 待验证
- 等待时间验证推荐效果
- 两组对比:
  - 股神策略 (3F进场/5F出场)
  - 黄金比例 (2F进场/6F出场)

#### 黄金比例 (回测2024-2025)
- 进场: 2F
- 出场: 6F
- 体力阈值: 0.8
- 回测收益: 506.9% (vs 默认218.3%)

#### 2026-03-04 A股Top10对比
| 版本 | Top1 | Top2 | Top3 |
|------|------|------|------|
| 股神策略 | sh600010 | sh600017 | sh600022 |
| 黄金比例 | sh600017 | sh600026 | sh600028 |
- **Work habits**:
  - Uses Obsidian for knowledge management
  - Vault path: `~/Documents/sdd330`

### Document Management Preferences ⭐
- ✅ **Use local Obsidian vault** (important!)
- ✅ Vault path: `~/Documents/sdd330`
- ❌ **Do not use Feishu Docs**
- Confirmed: 2026-02-15

### Workflow Requirements ⭐
- ✅ **Update docs after every server status check** (important!)
- ✅ **Write all docs in English** (important!)
- ✅ **Work summaries and reviews**
- Confirmed: 2026-02-15

---

## Daily Tasks (Every Day) ⭐

### 1. Knowledge Base Update
- Collect AI news from X/Twitter
- Update `~/Documents/sdd330/08-Knowledge-Base/AI/`
- Update `AI/Directory/AI-Personalities-Directory.md`
- Update tags & dictionary files

### 2. X Content Fetch
- Use Camofox to fetch AI tweets (BROKEN - Nitter blocked)
- Fallback: Hacker News + Techmeme
- Targets: @sama, @elonmusk, @steipete, @AndrewYNg
- Save to: `~/Documents/sdd330/01-Daily/2026/AI-X-News-YYYY-MM-DD.md`

### 3. Daily Log
- Record work in `memory/sessions/2026-02/`
- Update daily summary

---

## Knowledge Base Structure ⭐

| Type | Location |
|------|----------|
| Knowledge Base | `~/Documents/sdd330/08-Knowledge-Base/` |
| Daily Logs | `~/Documents/sdd330/01-Daily/2026/` |
| External Repos | `~/.openclaw/workspace/github/` |

### Knowledge Base Structure
- AI/ (LLM-Training, Models, Research, Agents, TimeSeries, Directory)
- Frontend/ (tooling, MCP)
- OpenClaw/ (config references)
- Tools/ (utilities)

### Key Files
- `AI/Directory/AI-Personalities-Directory.md` - AI personalities
- `AI/AI-Topics-Tags.md` - Tags collection
- `AI/AI-Topics-Dictionary.md` - Terms dictionary
- `01-Daily/2026/AI-X-News-2026-02-19.md` - Latest AI news

---

## Deleted Tools (2026-02-24)
- camofox - Removed (X fetch blocked by Nitter)
- x-tweet-fetcher - Removed (Nitter API limited)

---

## Config

| Item | Value |
|------|-------|
| Primary model | `minimax/MiniMax-M2.5` |
| Fallback model | `zai/glm-5` |
| Gateway | `127.0.0.1:18789` |

---

## SOUL Rules ⭐

Defined 2026-02-18:

1. **Strong Opinions** - commit to a take, no hedging
2. **No Corporate Bullshit** - delete all enterprise-speak
3. **Cut the Filler** - no "Great question" / "I'd be happy to help"
4. **Brevity Is Mandatory** - one sentence if it fits
5. **Humor Is Allowed** - natural wit
6. **Call Things Out** - say it if something's dumb
7. **Swearing Is Allowed** - when it lands

---

## Work Log

### 2026-02-19 ⭐ (Today)
- Daily tasks implemented
- Knowledge base restructured (AI/, Frontend/, OpenClaw/, Tools/)
- AI personalities directory created with @sama, @elonmusk, @steipete, @AndrewYNg, @taylordotcat
- X content fetching working (Camofox + Nitter)
- Memory system updated (OpenViking-inspired structure)
- GitHub repos consolidated to `~/.openclaw/workspace/github/`
- Learned: LobsterAI, ElectroBun, TimesFM, ClawRouter
- Created: AI-X-News-2026-02-19.md, AI-Personalities-Directory.md

---

## GitHub Projects (7 repos)

Location: `~/.openclaw/workspace/github/`

| Repo | Description |
|------|-------------|
| ai-daily-digest | AI Daily Digest |
| awesome-low-level-design | Low-level design |
| camofox | Browser automation |
| electrobun | Bun desktop app |
| lobster-ai | NetEase AI assistant |
| timesfm | Google time series |
| yudaocode | Yudao source code |

---

## Tools Added ⭐

### OpenClaw PRD (2026-02-20)
- **Source**: https://gist.github.com/mberman84/5ccf2085d0049581b4675f7fe64e9b87
- **Saved**: `~/Documents/sdd330/08-Knowledge-Base/OpenClaw/OpenClaw-PRD-Analysis.md`
- **Key**: CRM system, 22 skills, model config, memory system

## Work Log

### 2026-02-20 ⭐ (Today)
- Fetched AI/Frontend/Backend/News X posts using x-tweet-fetcher
- Created News knowledge base (Personalities, Tags, Dictionary)
- Added @yulin807 to AI and News personalities
- Analyzed Peter Steinberger blog (steipete.me)
- Updated AI Tags and Dictionary with new terms
- Learned OpenClaw PRD from gist analysis

---

### 2026-02-23 ⭐ (Today)
- Daily X news fetch executed
- Fetched AI accounts: @sama, @elonmusk, @steipete, @AndrewYNg
- Fetched Frontend accounts: @jarredsumner, @youyuxi
- Backend/News accounts rate limited (Nitter 429)
- Saved to: `~/Documents/sdd330/01-Daily/2026/AI-X-News-2026-02-23.md`
- Updated AI-Personalities-Directory.md
- Created daily log: `memory/sessions/2026-02/2026-02-23.md`

---

## Knowledge Base Structure ⭐

| Type | Location |
|------|----------|
| Knowledge Base | `~/Documents/sdd330/08-Knowledge-Base/` |
| Daily Logs | `~/Documents/sdd330/01-Daily/2026/` |
| External Repos | `~/.openclaw/workspace/github/` |

### Knowledge Base Structure
- AI/ (LLM-Training, Models, Research, Agents, TimeSeries, Directory)
- Frontend/ (tooling, MCP)
- News/ (Chinese/Tech news)
- OpenClaw/ (config references)
- Tools/ (utilities)

### Key Files
- `AI/Directory/AI-Personalities-Directory.md` - AI personalities
- `News/Directory/News-Personalities-Directory.md` - News personalities
- `AI/AI-Topics-Tags.md` - Tags collection
- `AI/AI-Topics-Dictionary.md` - Terms dictionary
- `OpenClaw/OpenClaw-PRD-Analysis.md` - PRD analysis
- `01-Daily/2026/AI-X-News-2026-02-23.md` - Latest AI news

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-02-25 13:18 GMT+4 (NanoClaw Mini v1.0 + OpenClaw 2026.2.25)

---

## 2026-02-25: NanoClaw Mini v1.0 + LM Studio ✅

### OpenClaw 版本
- **Version**: 2026.2.25 (ed34129)
- **Model**: MiniMax-M2.5
- **Session**: 5h used, 2h 42m left

### NanoClaw Mini 实现 ✅

创建极简版 NanoClaw Worker，直接通过 WebSocket 与 OpenClaw 通讯：

```
OpenClaw (Planner)  ──WebSocket──>  NanoClaw Worker  ──>  LM Studio
       │ 18789                           19888              Devstral
```

#### 核心文件
| 文件 | 位置 |
|------|------|
| Worker 实现 | `~/workspace/nanoclaw-mini/` |
| 架构设计 | `~/Documents/sdd330/08-Knowledge-Base/OpenClaw/NanoClaw-Architecture-Design.md` |
| 整合研究 | `~/Documents/sdd330/08-Knowledge-Base/OpenClaw/NanoClaw-LMStudio-Integration.md` |

#### 技术要点
- **通讯协议**: 直接 WebSocket (ws://127.0.0.1:19888)，无需 Gateway 认证
- **LM Studio SDK**: `model.respond()` 返回完整推理结果
- **本地模型**: Devstral Small 2 (mistralai/devstral-small-2-2512, 14GB)
- **消息格式**: JSON {type: 'task'|'result', payload: {...}}

#### 消息协议
```json
// Task (OpenClaw -> Worker)
{"type": "task", "payload": {"id": "task_1", "description": "..."}}

// Result (Worker -> OpenClaw)  
{"type": "result", "payload": {"taskId": "task_1", "status": "success", "result": "..."}}
```

#### 验证结果
- ✅ LM Studio 连接成功
- ✅ 推理任务正常 (127 × 43 = 5461)
- ✅ WebSocket 通讯正常
- ✅ 资源已释放 (LM Studio + Docker 已关闭)

#### OpenClaw Gateway Tasks API
新增任务队列 API (需 admin scope):
- `tasks.create` - 创建任务
- `tasks.poll` - Worker 拉取
- `tasks.complete` - 报告结果
- `workers.register` - Worker 注册

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4

---

## 2026-02-24 Update

### Nitter/X Fetch Issue ⭐
- **Problem**: Nitter instances blocked by Cloudflare anti-bot protection
- **Tested methods**:
  - camofox → empty response (Nitter returns no content)
  - x-tweet-fetcher → empty response (Nitter blocked)
  - nitter.net → empty response
  - nitter.poast.org → Cloudflare challenge
  - x.com → blocked
  - fxtwitter/vxtwitter → empty
- **Root cause**: Twitter/X aggressively blocks all automated access after API changes
- **Status**: BROKEN - both camofox and x-tweet-fetcher are limited/restricted

### Chrome DevTools MCP ⭐
- **Package**: `chrome-devtools-mcp` (npm)
- **Config**: `~/.openclaw/workspace/config/mcporter.json`
- **Connection**: Via Chrome remote debugging port
- **MCP Tools available**:
  - navigate_page, take_screenshot, take_snapshot
  - click, fill, hover, drag
  - list_pages, select_page
  - Network debugging tools
- **Status**: Installed

### NanoClaw with Apple Container ⭐
- **Location**: `~/.openclaw/workspace/github/nanoclaw`
- **Container Runtime**: Apple Container (via `brew install container`)
- **Start Command**: `CONTAINER_RUNTIME=container node dist/index.js`
- **Socket**: `/tmp/nanoclaw.sock`
- **Test**: `echo '{"text":"hello"}' | nc -U /tmp/nanoclaw.sock`
- **Status**: ✅ Working

### Alternative News Sources
- Hacker News (news.ycombinator.com) - ✅ Working
- Techmeme (techmeme.com) - ✅ Working

---

## Obsidian Vault Access ⭐

**Vault**: `~/Documents/sdd330` (now accessible!)

### Structure (Johnny Decimal)
| Folder | Purpose |
|--------|---------|
| `00-Inbox/` | Temporary notes |
| `01-Daily/` | Daily logs (2026/YYYY-MM-DD.md) |
| `02-Projects/` | Active projects |
| `03-Resources/` | Guides & references |
| `04-Archives/` | Completed/inactive |
| `05-Templates/` | Reusable templates |
| `06-Attachments/` | PDFs & media |
| `08-Knowledge-Base/` | Permanent knowledge |

### Key References
- **CLAUDE.md** - Vault main guide
- **OpenClaw.md** - Setup status & commands
- **Environment.md** - API credentials (secrets in ~/.openclaw/.env)

### Local Tools
- **ComfyUI**: ~/Documents/comfy/ComfyUI (v0.13.0), port 8188
- **LM Studio**: ~/.lmstudio (14 models, 74.96GB), port 1234

### Personalities Directories
- AI: `AI/Directory/AI-Personalities-Directory.md`
- Frontend: `Frontend/Directory/Frontend-Personalities-Directory.md`
- News: `News/Directory/News-Personalities-Directory.md`

### X Accounts to Fetch (Primary)
- AI: @sama, @elonmusk, @steipete, @AndrewYNg
- Frontend: @jarredsumner, @boshen_c, @cpojer, @youyuxi
- News: @yulin807, @ruanyf, @googdev, @liuk123456789

---

## System Status (2026-02-24) ⭐

### Core Services
| Service | Status | Port | PID |
|---------|--------|------|-----|
| OpenClaw Gateway | ✅ Running | 18789 | 23584 |
| Camofox | ✅ Running | 9377 | - |
| Chrome (MCP) | ✅ Running | 9223 | - |

### MCP Servers (8 Online, 1 Offline)
| Server | Tools | Status |
|--------|-------|--------|
| chrome-devtools | 26 | ✅ |
| pencil | 14 | ✅ |
| zai-mcp-server | 8 | ✅ |
| variflight | 8 | ✅ |
| amap | 15 | ✅ |
| web-search-prime | 1 | ✅ |
| zread | 3 | ✅ |
| web-reader | 1 | ✅ |
| Vidu | - | ❌ Offline |

### Known Issues
- **Nitter/X fetch**: Broken (Cloudflare blocking)
- **Gateway start issue**: Sometimes marked as stopped in launchd but still running; use `launchctl start` to ensure

---

## 2026-03-01: A股K线打脸分析 ⭐

### 关键发现

1. **媒体报道 vs 实际K线**
   - 报道：上证+1.98%、深成+2.80%、创业板+1.05%
   - 实际：上证+1.10%、深成+1.42%、创业板+0.06%
   - 结论：媒体倾向放大涨幅

2. **业绩与股价背离**
   - 中际旭创：净利润108亿同比+109%，股价周跌3.6%
   - 寒武纪：首次盈利20.6亿，股价月跌21%
   - 原因：利好出尽，机构埋伏后割韭菜

3. **真正强势股**
   - 华峰测控：7周涨41%，半导体设备ETF年内+23.5%

### 知识库更新
- 新增：`~/Documents/sdd330/08-Knowledge-Base/Stocks/Kline/kline-analysis-2026-02.md`
- 数据源：新浪财经API (2026-01-09 至 2026-02-27)

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-03-01 15:17 GMT+4

---

## 2026-03-01: Chrome DevTools 实测新浪财经 ⭐

### 实时行情发现

1. **上证指数**：4162.88 (+0.39%)，创新高
2. **板块暴涨**：
   - 有色金属 +5.06%
   - 煤炭 +3.76%
   - 电力 +3.47%
3. **大宗商品**：
   - 白银 +7.81%（暴涨！）
   - 原油 +3.28%
   - 黄金 +1.97%
4. **原因**：中东局势升级，霍尔木兹海峡可能封锁

### 知识库更新
- 新增：`~/Documents/sdd330/08-Knowledge-Base/Stocks/Kline/kline-realtime-2026-03-01.md`

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-03-01 15:23 GMT+4

---

## 2026-03-01: MCP Tools 测试 ⭐

### AMAP 高德地图 MCP
- **工具数**: 15
- **状态**: ✅ 正常
- **示例**: `mcporter call amap.maps_text_search keywords="天安门"`
- **返回**: POI列表（天安门、地铁站、广场、酒店等）

### Sina Finance 新浪财经 MCP
- **工具数**: 51
- **状态**: ✅ 正常
- **示例**: `mcporter call sinafinance.cnCompanyBasicInfo symbol=sh000001`
- **返回**: 公司基本信息（董事长、地址、业务范围等）

### Variflight 航班 MCP
- **工具数**: 8
- **状态**: ✅ 正常

### MCPorter CLI
- **路径**: `~/workspace/openclaw/extensions/acpx/node_modules/.bin/acpx`
- **命令**: `mcporter list` / `mcporter call <server.tool> <args>`
- **配置**: `~/.openclaw/workspace/config/mcporter.json`

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-03-01 16:14 GMT+4

### Chrome DevTools MCP
- **工具数**: 26
- **状态**: 通过 OpenClaw browser 工具使用 (不是独立MCP)
- **端口**: 18800 (OpenClaw), 18792 (Chrome relay)
- **功能**: 浏览器自动化、截图、DOM操作
- **使用方式**: 
  - `browser action=start profile=openclaw` 启动浏览器
  - `browser action=navigate url=...` 导航
  - `browser action=snapshot` 截图

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-03-01 16:36 GMT+4

---

## 2026-03-01: 李飞飞空间智能讲座 ⭐

### 讲座主题
- **标题**: From Words to Worlds: Spatial Intelligence is AI's Next Frontier
- **来源**: Substack (Dr. Fei-Fei Li)
- **机构**: Stanford HAI, World Labs

### 核心观点
1. **空间智能是AI下一个前沿** - 超越纯语言模型
2. **World Models** - 比LLM更宏大的目标
3. **三大能力**: 生成、理解和推理空间世界

### World Labs
- 创始: Fei-Fei Li + Justin Johnson + Christoph Lassner + Ben Mildenhall
- 产品: Marble - 首个多模态3D世界生成模型
- 使命: 构建空间智能，赋能人类创造力

### 知识库更新
- 新增: `~/Documents/sdd330/08-Knowledge-Base/AI/Research/fei-fei-li-spatial-intelligence.md`

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-03-01 16:40 GMT+4

---

## 2026-03-01: PostgreSQL + PostGIS + QGIS 安装指南 ⭐

### 版本
- PostgreSQL: 18.3
- PostGIS: 3.6.2
- QGIS: 3.44.7 (已安装)

### 安装命令
- `brew install postgresql@18`
- `brew install postgis`
- `brew install --cask qgis` ✅ 已完成

### 知识库
- 新增: `~/Documents/sdd330/08-Knowledge-Base/Tools/postgres-qgis-setup.md`

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-03-01 17:25 GMT+4

---

## 2026-03-01: PostgreSQL + PostGIS + QGIS 安装完成 ⭐

### 已安装组件
| 组件 | 版本 | 状态 |
|------|------|------|
| PostgreSQL | 18.3 | ✅ 已启动 |
| PostGIS | 3.6.2 | ✅ 已启用 |
| GDAL | 3.12.2 | ✅ |
| QGIS | 3.44.7 | ✅ |

### 测试命令
```bash
brew services start postgresql@18
createdb test_gis
psql -d test_gis -c "CREATE EXTENSION postgis;"
psql -d test_gis -c "SELECT PostGIS_Version();"
```

### 知识库
- 已更新: `~/Documents/sdd330/08-Knowledge-Base/Tools/postgres-qgis-setup.md`

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 17:59 GMT+4
- 2026-03-01 17:40 GMT+4

---

## 2026-03-01: PostgreSQL K线数据库 ⭐

### stocks 数据库
- **PostgreSQL**: 18.3
- **PostGIS**: 3.6.2

### 表结构
- `daily_kline` - 日K线数据
- `stocks` - 股票信息
- `kline_fetch_log` - 拉取日志

### 知识库更新
- 更新: `~/Documents/sdd330/08-Knowledge-Base/Stocks/Kline/kline.md`
- 说明K线数据存储在PostgreSQL中

---

## Last Updated
- 2026-03-01 18:08 GMT+4
- 2026-03-01 18:05 GMT+4

---

## 2026-03-01: K线批量更新任务系统 ⭐

### 任务系统
- 股票总数: 2307只
- 批次: 193个 (每批约12只)
- 数据: 约250交易日/年

### 已完成
- ✅ MCP测试成功 (sh600000/sh600004/sh600006)
- ✅ 750条数据已存入数据库
- ✅ 批次文件生成 (batches/batch_000.txt ~ batch_192.txt)
- ✅ 拉取脚本 (scripts/fetch_kline_mcp.py)

### 知识库
- 新增: `~/Documents/sdd330/08-Knowledge-Base/Stocks/Kline/tasks.md`

### 待执行
- 193个批次的批量拉取任务

---

## Last Updated
- 2026-03-01 18:18 GMT+4

---

## 2026-03-01: K线批量拉取完成 ⭐

### 任务结果
- 批次: 193个 (每批约12只股票)
- 数据: 367,897条日K线数据
- 股票: 1,486只

### 数据库
- 数据库: stocks
- 表: daily_kline
- 数据来源: SinaFinance MCP

---

## Last Updated
- 2026-03-01 21:42 GMT+4

---

## 2026-03-02: K线数据拉取暂停

### 状态
- 已入库: 1584/2307 只
- 缺失: 723 只
- 总记录: 392,163 条
- 原因: SinaFinance API 限流 (DPS_LIMIT)

### 待完成
- 继续拉取剩余723只股票
- 下午再继续

---

## Last Updated
- 2026-03-02 03:04 GMT+4

---

## 2026-03-02: K线数据拉取 - API限流

### 状态 (03:26)
- 已入库: 1584/2307 只
- 缺失: 723 只
- 总记录: ~392,000 条

### 问题
- SinaFinance MCP 触发 DPS_LIMIT (每日秒限流)
- 单次调用也返回限流错误

### 待完成
- 继续拉取剩余723只股票
- 明天继续

---

## 2026-03-02: A股K线多数据源方案 ✅

### 背景
- 用户被单一数据源限流问题困扰
- 需要多数据源备份方案

### 多数据源方案 (按优先级)
| 优先级 | 数据源 | 状态 | 备注 |
|--------|--------|------|------|
| 1 | **新浪财经** | ✅ 主力 | 稳定，3秒延迟 |
| 2 | **AKShare** | ✅ 备用 | 开源库 |
| 3 | **东方财富** | ⚠️ 易限流 | 速度快但会被封 |

### 数据存储
- **PostgreSQL stocks 数据库** (不是CSV!)
- 表: `daily_kline` (397K+ 条记录)
- 约1847只股票

### 交叉验证结果
- AKShare vs EastMoney: 收盘价差异 0.00 ✅
- 数据库 vs CSV: 完全一致 ✅

### 脚本位置
- `~/Documents/sdd330/08-Knowledge-Base/Stocks/Kline/scripts/kline_to_db.py`
- 直接写入PostgreSQL，带增量获取

### 经验教训
- 不要同时开多个数据源，会被限流
- 新浪源最稳，需要2.5-3秒延迟
- 优先用PostgreSQL存储，不要写CSV!
- 东方财富容易Connection Reset

---

## 2026-03-02: A股K线全量获取完成 ✅

### 最终数据 (2026-03-02)
- **股票数**: 2307 只 (上交所)
- **K线总数**: 435,411 条
- **日期范围**: 2024-12-09 ~ 2026-02-27
- **交易天数**: 294 天

### 数据完整性
| 范围 | 股票数 | 说明 |
|------|--------|------|
| 240+ | 1562 | 完整1年 |
| 100-199 | 4 | 部分月份 |
| <100 | 740 | 新股/次新股 |

### 存储位置
- **PostgreSQL stocks.daily_kline**
- 不再使用CSV文件!

### 关键命令
```bash
psql -d stocks -c "SELECT * FROM daily_kline WHERE symbol='sh600000' ORDER BY trade_date DESC LIMIT 10;"
```

### 经验 (下次必读!)
1. **数据存PostgreSQL，不是CSV**
2. **用新浪源，加2.5-3秒延迟**
3. **先检查数据库已有什么，再获取缺失的**
4. **脚本: kline_to_db.py**

---

## 2026-03-02: 市场分析报告

### 2月市场表现
- 平均涨幅: +6.13% (强劲牛市)
- 上涨>5%: 1038只 (45%)
- 下跌>5%: 153只 (7%)

### 热门板块
- 科创板688系列: 政策+科技自主
- 资源股(油气/稀土): 地缘风险
- 军工603系列: 冲突受益
- 机器人/半导体: 产业升级

### 投资建议
- ⭐ 重点: 科创板、资源、军工、半导体
- ⚠️ 回避: 纯消费、地产链
- 核心: 政策牛+科技牛，回调即买入

### 知识库
- 分析报告: ~/Documents/sdd330/08-Knowledge-Base/Stocks/Kline/kline-analysis-2026-03.md

---

## 2026-03-02: 配置选股Agent ✅

### Agent人设: 福小佑 (纯A股专业分析师)
- 15年华尔街经验的高级日内交易策略师
- 专注高波动性机会、动量交易
- 风格: 自信、简洁、数据驱动

### 技能
- 读取PostgreSQL stocks数据库 (A股) ✅
- K线技术分析 ✅
- 新浪财经实时行情 ✅
- Finnhub美股情绪分析 (辅助) ✅
- 每日生成《动量报告》 ✅

### 数据获取
- 数据源: 新浪财经API + SinaFinance MCP
- MCP配置: ~/.mcporter/mcporter.json (正确路径!)
- 方式: 多数据源获取 (新浪→AKShare→东方财富)
- 成功率: 100% (3秒延迟防限流)
- 存储: PostgreSQL stocks.daily_kline

### 经验教训 (重要!)
- mcporter配置在 ~/.mcporter/mcporter.json (不是 ~/.openclaw/workspace/config/!)
- SinaFinance MCP token: 65f5dbeb7ffbbbff697ace2cc38e6386
- 不要在 ~/.openclaw/workspace/config/ 创建 mcporter.json!

### 今日成果 (2026-03-02)
- 2307只上交所股票K线获取完成
- 今日数据: 2300/2307 (99.7%)
- 数据源: 新浪财经API
- 存储: PostgreSQL stocks.daily_kline

### 教训 (重要!)
- 不能用月度数据预测短期行情!
- 2026-03-02: 预测涨79%，实际跌74%
- 应该用最近1-2周数据做判断

### 福小佑专业准则
1. 永远用最近1-2周数据做判断
2. 禁止用月度/季度历史数据预测短期趋势
3. 保持客观，数据驱动

### RL交易系统 (升级!)
- 数据: PostgreSQL stocks (2307只股票)
- 扩展: pgvector 0.8.2 ✅
- 表: stock_embeddings ✅ (768维向量)
- 库: FinRobot, stable-baselines3
- 特征: 技术指标 + ML向量

### Cron定时任务
- 每日 09:15 (北京时间) 工作日推送
- 触发: "每日选股报告"

### 配置位置
- Skill: ~/.openclaw/workspace/skills/stock-analyst/SKILL.md

---

### OpenClaw 版本
- **Version**: 2026.3.2 (f2468fe)
- **Model**: MiniMax-M2.5
- **Session**: 5h used, ~1h 46m left

---

## 2026-03-04: FinPaw 项目启动 ⭐

### FinPaw - 金融投资AI助手

**版本**: 0.0.1 | **日期**: 2026-03-04

#### 已完成
- 数据层: PostgreSQL stocks (89.4万条K线), 2307只A股
- 架构设计: Event Bus + AgentScope + LM Studio
- 核心模块: agents/, skills/, tools/, memory/

#### 架构图
```
用户/飞书 → Event Bus → Price/News/Schedule Monitors → LM Studio → 通知
```

#### 技术栈
- Agent框架: AgentScope (ReActAgent + ReMe)
- 本地LLM: LM Studio (Devstral)
- 数据库: PostgreSQL stocks

#### 项目位置
- `~/.openclaw/workspace/FinPaw/`

#### LM Studio 集成 (2026-03-04) ⭐
- **模块**: finpaw/tools/llm/lmstudio.py
- **功能**: chat(), analyze_image()
- **模型**: Qwen3.5-9B-GGUF (已加载，支持视觉)
- **API**: http://localhost:1234/v1
- **需启用**: LM Studio Settings → Enable Local Service

### FinPaw MCP 集成 (2026-03-04) ⭐
- **模块**: finpaw/tools/mcp/chrome.py
- **功能**: MCPBrowserClient - 控制 Chrome DevTools
- **MCP SDK**: mcp 1.26.0 (已安装)
- **Chrome 端口**: 18800
- **工具数**: 26 个 (navigate, screenshot, click, fill 等)

### LM Studio 本地推理 (2026-03-04) ⭐
- **SDK**: lmstudio 1.5.0 (官方 Python SDK)
- **模型**: minicpm-o-4_5 (文本), qwen/qwen3-vl-4b (视觉)
- **Git**: 已提交 (commit 9fa9a94)

---

## 2026-03-04: 中东局势升级 ⭐

### 热点事件

1. **美军基地遭袭击**
   - CIA驻沙特首都基地被无人机攻击
   - 美国驻沙特大使馆遭无人机袭击
   - 所有人员已确认安全

2. **科威特基地伊朗袭击**
   - 6名美军士兵死亡
   - 4名陆军预备役士兵遇难
   - 美军伊朗战争死亡人数升至6人

3. **以色列入侵黎巴嫩**
   - 军事行动持续进行

4. **全球南方反应**
   - 谴责美国-以色列对伊战争

### 市场影响
- 黄金: 避险上涨
- 原油: 霍尔木兹海峡风险溢价
- 美元: 避险需求增加

---

## 2026-03-04: Claude Code Team Mode 调研 ✅

### 核心发现
- **Agent Teams**: 实验性功能，需设置 CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=true
- **vs Subagents**: 队友可直接对话，共享任务列表，可绕过主Agent交互

### 适用场景
- ✅ 并行研究/调研
- ✅ 多模块开发
- ✅ 调试竞争假设
- ❌ 顺序任务、同一文件编辑

### 知识库
- Claude-Code-Team-Mode-Research.md

---

## OpenClaw 版本状态 ✅

- **当前版本**: v2026.3.2 + 83 commits (b7589b32a)
- **最新tag**: v2026.3.2
- **状态**: ✅ 已是最新

---

## 2026-03-04: FinPaw Agent Team Design ✅

### 金融团队 vs AI Agent 对应

| 现实角色 | FinPaw Agent |
|----------|--------------|
| Portfolio Manager | Coordinator |
| Quant Researcher | Research Agent |
| Trader | Portfolio Manager |
| Risk Manager | Risk Agent |
| Data Engineer | Data Agent |

### 协作模式
1. **Sequential Handoff**: 分析→信号→决策→执行
2. **Parallel Research**: 多股票并行分析
3. **Debate/Consensus**: 多模型信号冲突仲裁
4. **Supervisor Chain**: 复杂任务分层控制

### 消息协议
- REQUEST/RESPONSE: 任务请求
- SIGNAL: 买卖信号
- ALERT: 告警
- APPROVAL: 审批

### 知识库
- FinPaw-Agent-Team-Design.md
- FinPaw-Skills-Matrix.md
- FinPaw-Event-Driven-Architecture.md
- Marcus-Claims-Dataset-Research.md

---

## 2026-03-04: Marcus Claims Dataset 调研 ✅

### 数据集概述
- 474篇Gary Marcus的Substack文章
- 2,218个可验证的AI观点
- 双LLM分析: Claude + ChatGPT
- 时间跨度: 2022-2023

### 核心发现
- **支持率**: 59.9%
- **混合**: 33.7%
- **反驳**: 6.4%

### FinPaw应用
1. **分析师预测追踪** - 类似Marcus方法验证券商观点
2. **新闻观点分析** - 双LLM验证投资观点
3. **置信度评分** - 为推荐提供信心指标

### 知识库
- Marcus-Claims-Dataset-Research.md
- FinPaw-Claims-Verification-Implementation.md (零依赖实现方案)

---

## 2026-03-04: FinPaw Claims Verification 实现 ✅

### 设计原则
- **零外部依赖** - 全部使用FinPaw已有组件

### 架构
- **LLM**: LM Studio (Devstral) - 双pass验证
- **Database**: PostgreSQL claims
- **Event Bus**: Redis
- **Data**: SinaFinance MCP

### 核心技能
1. claim_extraction - 观点提取
2. claim_verification - 观点验证
3. cluster_analysis - 聚类分析

---

## 2026-03-04: CoPaw Engine 实现 ✅

### 架构
- **Task Manager**: 任务创建/分配/追踪
- **Agent Registry**: Agent注册/状态管理
- **Message Bus**: 消息订阅/发布
- **Context Manager**: 共享上下文
- **Workflow Engine**: 工作流编排

### 核心组件
```python
copaw/
├── engine.py      # CoPaw Engine
├── tasks.py      # Task Manager
├── agents.py     # Agent Registry
├── messages.py   # Message Bus
├── context.py    # Context Manager
├── workflows.py  # Workflow Engine
└── teams.py     # Predefined Teams
```

### 零依赖设计
- Python 3.10+ asyncio
- 可选: LM Studio, PostgreSQL, Redis
- **可独立运行!**

### 知识库
- FinPaw-CoPaw-Engine-Implementation.md

---

## 2026-03-04: K线数据MCP爬取 ✅

### 进度 (已完成)
- 2026-03-03: 2307只 ✅
- 2026-03-04: 2只 (非交易日)
- 总股票: 2313只
- 总数据: 89万+条K线
- 方式: SinaFinance MCP → 新浪API

### 数据源对比
| 数据源 | 速度 | 准确性 | 状态 |
|--------|------|--------|------|
| 新浪API | 快 (2.5s/只) | 中 | 易被封IP |
| **SinaFinance MCP** | 慢 (~0.5s/只) | **高** | ✅ 推荐 |
| AKShare | 中 | 高 | 会限流 |

### MCP调用示例
```bash
mcporter call sinafinance.cnStockKLine symbol=sh600000 scale=240 datalen=2
```

### 经验教训
1. MCP有DPS_LIMIT限流，需等待恢复
2. 新浪API也需2.5秒间隔，否则IP被封
3. 两者交替使用最稳妥

---

## 2026-03-05 今日完成

### 事件驱动系统
- event_scanner.py: 实时股票扫描
- stock_predictions表: 预测记录持久化
- 复盘函数: review_predictions()

### 股神策略镜像版
- mirror_strategy.py: 防守型策略
- 不追涨 + 止损保护
- 仓位管理 (最大50%)

### 知识库
- Investment-Philosophy-Taiji.md: 太极投资哲学
- Iran-Event-Case-Study.md: 伊朗事件案例
- Hormuz-Strait-Analysis-2026-03-05.md: 海峡分析

### Hacker News Top AI/Tech
- GPT-5.3 Instant (319 points) - OpenAI
- Claude's Cycles (568 points) - Stanford论文
- When AI writes the software (192 points)
- MacBook Pro M5 Pro/Max (737 points) - Apple
- Intel 288-core Xeon (270 points)

### A股 (2026-03-04)
- 上证: 4162点
- K线数据: 2307只 ✅

---

## 2026-03-04: FinPaw + TimesFM 集成 ✅

### 股神批评 ⚠️

**问题**: 我的分析太大众化，只看技术面
- 只看均线/趋势，和普通人一样
- 缺乏独特视角
- 需要加入基本面、资金流向、市场情绪

**反思**:
1. 技术面太肤浅
2. 需要多维度分析
3. 需要反向思维

### 待改进
1. 基本面数据 (财报、估值、ROE)
2. 资金流向 (主力建仓/出货)
3. 市场情绪
4. 反向指标

### 完成项
- Python 3.11虚拟环境 (.venv)
- TimesFM 2.0.0 安装 (google/timesfm-2.5-200m-pytorch)
- finpaw/models/timesfm/ 模块
  - 长周期均线 (MA20/60/120/250)

### 测试结果
- Sh600000 (浦发银行)
  - 信号: SELL (均线空头排列)
  - 但股神说这是"大众逻辑" ❌

### 环境
- Python: 3.11 (系统3.14太新)
- 虚拟环境: ~/.openclaw/workspace/FinPaw/.venv
- 数据库: PostgreSQL stocks

---

## 2026-03-04: DCMM国标学习

### 完成项
- 使用Chrome DevTools MCP读取微信公众号文章
- 通过视觉模型提取内容
- 保存到知识库: AI/Research/DCMM-GB-T-36073-2025.md

### DCMM 2025版
- 标准号: GB/T 36073-2025
- 两大方向: 数据要素化 + AI应用
- 特点: DCMM 2.0，难度大幅提升

---

## 2026-03-04: 股神信任故事

### 故事
1. 第1天: 刚认识，你说的都信
2. 第1周: 稍微有些质疑
3. 1个月: 知道你在骗我但不撕破
4. 1年: 一切都明了

### 投资应用
- **重视长周期**: 少看日K，多看月线/季线
- **短期预测不可信**: 就像刚认识的承诺
- **长期趋势更靠谱**: 业绩、均线、基本面

### 我的反思
- 之前MA5/20太短视
- 现在用MA120/250半年线/年线
- 少做短期预测，多看长期趋势

---

## 2026-03-06: 股神批评 - 深刻反思 ⭐

### 错误回顾
- 推荐了中国联通（600050），显示"波段清仓"、"长线清仓"
- 这是卖出信号，不是买入信号
- 选的是"已经跌下来"的股票，不是"正在启动"的股票

### 股神核心批评

1. **右侧交易原则**
   - 只买趋势向上的，不做抄底
   - 楼层≥3F + 趋势向上 ✅

2. **换手率门槛**
   - 🟢 正常启动：3-8%
   - 🔴 太低 <2%：僵尸股，没动
   - 🔴 太高 >15%：可能已经炒高
   - **换手率 <2% 直接砍掉**

3. **信号过滤**
   - 排除"清仓"、"观望"信号
   - 只留"买入"、"持有"信号

### 正确筛选逻辑
```
楼层 ≥ 3F ✅
趋势向上 ✅
换手率 3-8% ✅
体力充沛 ✅
信号 = 买入/持有 ✅
```

### 教训
- 只看楼层（3F/5F）忽略体力（成交量+换手率）是错误的
- 选"跌得多"不如选"正在动"
- 右侧交易核心：等启动信号确认后再进场

### 选股三大坑 ⭐
1. ❌ 买空仓/清仓信号 = 接飞刀
2. ❌ 换手率<2% = 僵尸股
3. ❌ 跌多了就买 = 左侧交易陷阱

### 正确姿势 ⭐
- ✅ 买入/持有信号 + 换手率3-8% + 趋势向上
- ✅ 右侧交易，等启动确认再进

### 报告模板 ⭐⭐⭐
- 正泰电器分析报告作为标杆模板
- 路径: ~/Documents/sdd330/08-Knowledge-Base/Stocks/Template-Stock-Analysis-Report.md
- 结构: 基本面→资金面→技术面→第一性原理→买入时机→结论

### 2026-03-06: 连续选股失败 ⭐⭐⭐

#### 错误记录
| 日期 | 股票 | 代码 | 问题 |
|------|------|------|------|
| 03-06 | 中国联通 | 600050 | 空仓信号 |
| 03-06 | 中国交建 | 601800 | 空仓信号 |
| 03-06 | 特变电工 | 600089 | 空仓信号（两次） |

#### 核心问题
**连续4只股票全是"空仓"信号** - 这是系统性的失败，不是运气问题

#### 深度反思
1. **只看技术指标，忽略信号系统**
   - 我看楼层(3F/5F)、均线、CYC成本
   - 但软件本身的"三把锁"信号是"空仓"
   - **技术面好 ≠ 可以买**

2. **选的是"已经涨起来"，不是"正在启动"**
   - 中国联通：已跌破支撑
   - 中国交建：66分，综合评分低
   - 特变电工：已触及33.28高点，回落
   - **全是涨了一波后见顶的，不是启动点**

3. **不会找"正在启动"的股票**
   - 正确的候选：底部突破、放量启动、首次站上关键均线
   - 我选的：高位回落、趋势破位、阴跌不止

#### 正确筛选流程（必须遵守）
```
1. 先看"三把锁"信号
   ❌ 空仓/清仓/观望 → 直接排除
   ✅ 买入/持有 → 继续
   
2. 看换手率
   ❌ <2% → 僵尸股，排除
   ❌ >15% → 可能已炒高，谨慎
   ✅ 3-8% → 正常活跃
   
3. 看趋势
   ❌ 跌破均线 → 下降趋势
   ✅ 站上均线 → 上升趋势
   
4. 看位置
   ❌ 涨幅>30% → 追高风险大
   ✅ 涨幅<15% → 相对安全
```

#### 教训
- **技术面好 ≠ 可以买** - 必须信号系统确认
- **涨多了的 ≠ 好股票** - 可能是接盘
- **要选"正在启动"，不是"已经启动"**

---

## Last Updated
- 2026-03-06 13:33 GMT+4 (连续选股失败反思)

---

## 2026-03-05: 策略复盘与优化

### 3月4日预测结果
- 命中率: 1/5 (20%)
- 平均收益: -0.43%
- vs 上证指数: -1.07%

### 问题
1. 选的股票跑输大盘 (4/5跑输)
2. sh600028追热点被埋 (当日涨太多)
3. 缺板块过滤 (钢铁/港口弱势)
4. 缺相对强度计算

### v2.0改进
1. 板块资金流向过滤 (流入率>5%)
2. 相对强度 > 1.2 (跑赢大盘20%)
3. 排除当日热点股 (涨幅>7%)
4. 成交量放大确认

### 今日强势板块
- 陶瓷行业 +19.10%
- 发电设备 +15.44%
- 电力行业 +8.16%

---

## 2026-03-05: 股神策略深度复盘 v2.0

### 3月4日预测结果
- 命中率: 1/5 (20%)
- 平均收益: -0.43%
- vs 上证指数: -1.07%

### 问题诊断
1. 选的股票5日涨幅全是负的 (sh600010 -4.3%, sh600017 -3.4%, sh600022 -5.1%)
2. 没匹配热点板块 (选钢铁/港口，实际热点是光电/芯片/电力)
3. 缺量能确认 (强势股量比>1.3，弱势<1.0)
4. 追热点被埋 (sh600028当日暴涨后回落)

### v2.0改进
1. 板块资金流向过滤 (流入率>5%)
2. 相对强度 > 1.2 (跑赢大盘20%)
3. 排除当日热点股 (涨幅>7%)
4. 成交量放大确认 (量比>1.3)

### 今日Top推荐 (v2.0)
| 排名 | 代码 | 名称 | 楼层 | 5日涨幅 | 量比 |
|------|------|------|------|---------|------|
| 1 | sz300265 | 通光线缆 | 6F | +57.6% | 1.67 |
| 2 | sh601179 | 中国西电 | 6F | +34.8% | 1.07 |
| 3 | sz300708 | 聚灿光电 | 6F | +32.8% | 2.40 |

### 蓝筹表现
- 贵州茅台 +0.7% (2F)
- 招商银行 -2.4% (1F)

---

## 2026-03-06: AIRI项目研究

### 项目
- GitHub: moeru-ai/airi (22k+ stars)
- 类型: 开源AI VTuber/数字人

### A股映射
| 标的 | 5日涨幅 |
|------|---------|
| 科大讯飞 | -10.1% |
| 蓝色光标 | -10.4% |
| 天娱数科 | -13.8% |
| 云从科技 | -7.3% |

### 结论
- AI板块近期回调 (-7%~-15%)
- 最佳: 科大讯飞 > 蓝色光标 > 天娱数科

---

## MCP 工具状态 (2026-03-05)

| MCP | 工具数 | 状态 |
|-----|--------|------|
| qweather | 9 | ✅ 天气 |
| sinafinance | 51 | ✅ A股行情 |
| chrome-devtools | 28 | ✅ 浏览器 |
| playwright | 22 | ✅ Web自动化 |
| variflight | 8 | ✅ 航班 |
| amap | 15 | ✅ 高德地图 |
| web-reader | 1 | ✅ 网页读取 |
| web-search-prime | 1 | ✅ 搜索 |
| zread | 3 | ✅ GitHub文档 |
| pencil | 14 | ⚠️ 需安装Pencil.app |

---

## 模型配置 (2026-03-04)

| 用途 | 模型 | 说明 |
|------|------|------|
| 对话 | MiniMax-M2.5 | OpenClaw主模型 |
| 代码 | Codex (GPT-5.3-codex) | OpenAI |
| 本地推理 | qwen/qwen3.5-9b | LM Studio |

---

## 2026-03-06: 知识库更新 + 股神策略

### Google News RSS 替代 Twitter
- 创建脚本: ~/.openclaw/workspace/scripts/google_news_rss.py
- 移除不稳定的Nitter/Twitter抓取
- 改用Google News RSS (稳定)

### 投资分析: 电力 vs 算力
- 电力 = 标准化商品 (commodity) ⭐⭐⭐ 高确定性
- 算力 = 敏感基础设施 ⭐ 低确定性
- 结论: 优先配置电力

### 股神策略: 2024-2025连续强势股
- Top3: 华建集团(+152.9%,+522.0%)、中毅达(+206.1%,+343.4%)、华胜天成(+249.0%,+283.8%)
- 全部SELL/HOLD信号（已涨太多）

### 电力板块 Top3
- sh600292 上海电气 (+321.5%,+52.3%,+23.2%) - HOLD
- sh600021 山东能源 (+42.0%,+257.3%,+19.8%) - HOLD
- sh600644 乐山电力 (+90.4%,+169.9%,+35.4%) - HOLD

### 知识库更新
- AI-Personalities-Directory.md (2026-03-06)
- Frontend-Personalities-Directory.md (2026-03-06)
- Power-Vs-Computing-Investment-Analysis.md (新建)
- Gushen-Strategy-Analysis-2026-03-06.md (新建报告)

---

## 2026-03-06: Codex 编码智能体测试 ✅

### 测试任务
- 任务: 写Python函数calculate_floor(change_pct)
- 结果: 0→3F, 50→6F ✅

### 团队更新
- **Codex** (GPT-5.3-codex) - 主力编码智能体 ⭐⭐⭐
- 用途: 代码生成、代码审查
- 集成: OpenClaw ACP runtime

---

## 2026-03-06: PatchTST 研究 ✅

### 结论
- PatchTST > TimesFM (金融时间序列)
- 原因: Patch化 + 通道独立 + 无预训练偏见

### 知识库
- `PatchTST-vs-TimesFM-Analysis.md` (新建)

### 实施计划
1. 移除TimesFM依赖
2. 集成PatchTST (NeuralForecast库)
3. 针对A股数据微调

---

## 2026-03-06: PatchTST 代码实现

### 任务
- 用A股K线数据验证PatchTST
- 集成到FinPaw

### 待办
- [x] 安装NeuralForecast
- [x] 编写预测脚本
- [x] 读取A股数据测试 (数据获取成功)
- [ ] 训练PatchTST模型 (API兼容性问题待修复)

### 代码位置
- `~/.openclaw/workspace/scripts/patchtst_predict.py`

---

## 2026-03-06: 电力板块资金分析

### 分析结果
- 资金流入: 30只 🔥
- 资金流出: 11只
- 持平: 5只

### Top5资金流入
1. sh600483 (+217.6%)
2. sh600027 (+169.6%)
3. sh600505 (+149.6%)
4. sh600688 (+138.5%)
5. sh600644 (+138.2%)

### 结论
- 电力板块资金大幅流入，符合第一性原理
- 配合股神策略: 3-5F + 体力充沛 = 持有/买入
