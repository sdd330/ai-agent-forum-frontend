# openclaw-auto-update

> Auto-update OpenClaw from source when new version is detected

## Trigger

Run manually or via cron:
- Check for new version from @openclaw X posts
- Compare with local version
- Auto-update if newer version available

## Actions

### 1. Check Version
- Fetch latest @openclaw tweets via x-tweet-fetcher
- Parse version from tweet (format: `2026.2.X`)
- Get local version from `package.json`

### 2. Update if Needed
If remote version > local version:
```bash
cd ~/workspace/openclaw
git fetch origin main
git pull origin main
pnpm build
launchctl unload ~/Library/LaunchAgents/ai.openclaw.gateway.plist
launchctl load ~/Library/LaunchAgents/ai.openclaw.gateway.plist
```

### 3. Report
- Send notification with update result
- Include old/new version numbers

## Usage

```bash
# Manual run
python3 ~/workspace/openclaw/scripts/auto_update.py

# Or use skill
ask openclaw-auto-update
```

## Dependencies

- x-tweet-fetcher (for fetching tweets)
- git, pnpm
- launchctl (for restart)

## Config

| Variable | Default | Description |
|----------|---------|-------------|
| OPENCLAW_DIR | ~/workspace/openclaw | Source directory |
| CHECK_INTERVAL | daily | How often to check |

---

*Part of OpenClaw automation suite*
