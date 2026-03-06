#!/usr/bin/env python3
"""
OpenClaw Auto Update Script

Fetches @openclaw tweets to detect new versions,
updates source code and restarts gateway if needed.
"""

import subprocess
import re
import os
import sys
import json
from pathlib import Path

OPENCLAW_DIR = os.path.expanduser("~/workspace/openclaw")
LAUNCHD_PLIST = os.path.expanduser("~/Library/LaunchAgents/ai.openclaw.gateway.plist")


def run_cmd(cmd, cwd=None):
    """Run shell command and return output."""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=cwd)
    return result.returncode, result.stdout, result.stderr


def get_local_version():
    """Get current OpenClaw version from package.json."""
    pkg_file = Path(OPENCLAW_DIR) / "package.json"
    if not pkg_file.exists():
        return None
    import json
    with open(pkg_file) as f:
        data = json.load(f)
    return data.get("version", "")


def fetch_remote_version():
    """Fetch latest version via GitHub API."""
    print("  📡 Using GitHub API...")
    result = subprocess.run(
        ["curl", "-s", "https://api.github.com/repos/openclaw/openclaw/tags"],
        capture_output=True, text=True
    )
    
    if result.returncode == 0:
        try:
            import json
            tags = json.loads(result.stdout)
            if tags:
                tag = tags[0]["name"]
                if tag.startswith("v"):
                    tag = tag[1:]
                return tag, None
        except:
            pass
    
    return None, "Failed to fetch remote version"


def compare_versions(local, remote):
    """Compare version strings. Returns True if remote > local."""
    if not local or not remote:
        return False
    
    # Extract version numbers
    local_match = re.search(r'2026\.2\.(\d+)', local)
    remote_match = re.search(r'2026\.2\.(\d+)', remote)
    
    if not local_match or not remote_match:
        return False
    
    local_num = int(local_match.group(1))
    remote_num = int(remote_match.group(1))
    
    return remote_num > local_num


def update_openclaw():
    """Update OpenClaw from source."""
    print("🔄 Updating OpenClaw from source...")
    
    # Git pull
    print("  📥 Pulling latest code...")
    code, stdout, stderr = run_cmd("git fetch origin main", cwd=OPENCLAW_DIR)
    if code != 0:
        return False, f"Git fetch failed: {stderr}"
    
    code, stdout, stderr = run_cmd("git pull origin main", cwd=OPENCLAW_DIR)
    if code != 0:
        return False, f"Git pull failed: {stderr}"
    
    # Build
    print("  🔨 Building...")
    code, stdout, stderr = run_cmd("pnpm build", cwd=OPENCLAW_DIR)
    if code != 0:
        return False, f"Build failed: {stderr}"
    
    # Restart gateway
    print("  🔄 Restarting Gateway...")
    run_cmd(f"launchctl unload {LAUNCHD_PLIST}")
    import time
    time.sleep(2)
    run_cmd(f"launchctl load {LAUNCHD_PLIST}")
    
    return True, "Updated successfully"


def main():
    print("🦞 OpenClaw Auto Update")
    print("=" * 40)
    
    # Get versions
    local_version = get_local_version()
    print(f"📍 Local version: {local_version}")
    
    remote_version, error = fetch_remote_version()
    if error:
        print(f"❌ Error fetching remote version: {error}")
        sys.exit(1)
    
    print(f"🌐 Remote version: {remote_version}")
    
    # Compare
    if compare_versions(local_version, remote_version):
        print(f"🆕 New version available: {remote_version}")
        
        success, message = update_openclaw()
        if success:
            print(f"✅ {message}")
            new_version = get_local_version()
            print(f"🚀 Now running: {new_version}")
        else:
            print(f"❌ Update failed: {message}")
            sys.exit(1)
    else:
        print("✅ Already on latest version")


if __name__ == "__main__":
    main()
