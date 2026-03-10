# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## Knowledge Sources

### Open Books (Academic)

| Source | URL | Description |
|--------|-----|-------------|
| Open Books Hong Kong | https://openbookshongkong.com | HK university open access books (CC BY-NC-ND 4.0) |

---

## Browser Automation Tools

### PinchTab
- **Version**: 0.7.7
- **Install**: `npm install -g pinchtab`
- **Server**: `pinchtab` (port 9867)
- **Features**:
  - HTTP API + CLI
  - Token-efficient (800 tokens/page)
  - Headless/Headed modes
  - Multi-instance support
  - Profile management

**Commands**:
```bash
pinchtab nav <url>           # Navigate
pinchtab snap -i -c          # Get interactive elements
pinchtab click <ref>         # Click element
pinchtab text                # Extract text
pinchtab ss                  # Screenshot
```

**Tested**: ✅ Working with Hacker News and Sina Finance

---

## Video Tools

### AutoClip
- **GitHub**: https://github.com/zhouxiaoka/autoclip
- **Description**: AI-powered video clipping and highlight generation
- **Language**: Python (FastAPI) + React

**Features**:
- 🎬 Multi-platform: YouTube, Bilibili, local files
- 🤖 AI analysis: Tongyi Qwen (通义千问) for content understanding
- ✂️ Auto-clipping: Smart highlight detection
- 📚 Smart collections: AI推荐+手动创建合集
- 🚀 Real-time: WebSocket progress updates

**Tech Stack**:
- Backend: FastAPI + Celery + Redis
- AI: Qwen VL (视觉理解)
- Frontend: React + TypeScript + Ant Design
- Video: yt-dlp + FFmpeg

**Requirements**:
- Docker 20.10+
- Python 3.8+
- Node.js 16+
- Redis 6.0+
- FFmpeg
- 4GB+ RAM, 10GB+ storage

**Quick Start**:
```bash
git clone https://github.com/zhouxiaoka/autoclip.git
cd autoclip
./docker-start.sh
```

**Use Cases**:
- 自动从B站/YouTube提取高光时刻
- 视频二次创作
- 内容分析和切片
- 智能合集生成

---

## Intelligence/Monitoring Tools

### World Monitor
- **GitHub**: https://github.com/koala73/worldmonitor
- **Website**: https://worldmonitor.app
- **License**: AGPL-3.0
- **Tech**: TypeScript, Tauri

**Features**:
- 📰 **News Aggregation**: 435+ curated feeds across 15 categories
- 🗺️ **Geospatial**: Interactive 3D globe with 45 data layers
- 🤖 **AI-Powered**: Local LLM support (Ollama/LM Studio)
- 📊 **Market Radar**: 7-signal market analysis
- 🌐 **Multi-language**: 21 languages support

**Sub-sites**:
- https://worldmonitor.app - Main
- https://tech.worldmonitor.app - Tech
- https://finance.worldmonitor.app - Finance
- https://commodity.worldmonitor.app - Commodities

**Downloads**:
- Windows/macOS/Linux desktop apps
- PWA installable

**Use Cases**:
- 全球情报监控
- 地缘政治事件追踪
- 市场情绪分析
- 大宗商品监控

---

## AI Agent Skills

### OpenAI Skills Repo
- **GitHub**: https://github.com/openai/skills
- **Install**: `$skill-installer <skill-name>`

**Available Skills (37 curated)**:

| Category | Skills |
|----------|--------|
| **Browser** | playwright, playwright-interactive |
| **Frontend** | figma, figma-implement-design |
| **Backend** | aspnet-core, doc, pdf, spreadsheet |
| **DevOps** | cloudflare-deploy, netlify-deploy, render-deploy, vercel-deploy |
| **AI/ML** | imagegen, sora, speech, transcribe |
| **Productivity** | jupyter-notebook, slides, screenshot |
| **Notion** | notion-knowledge-capture, notion-meeting-intelligence, notion-research-documentation, notion-spec-to-implementation |
| **Security** | security-best-practices, security-ownership-map, security-threat-model |
| **GitHub** | gh-address-comments, gh-fix-ci |
| **Other** | linear, chatgpt-apps, openai-docs, sentry |

**Example**:
```bash
$skill-installer playwright-interactive
$skill-installer figma
$skill-installer notion-knowledge-capture
```

Add whatever helps you do your job. This is your cheat sheet.
