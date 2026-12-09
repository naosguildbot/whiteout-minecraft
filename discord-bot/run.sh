#!/bin/bash
# Keeps the Discord bot running. Started in screen "mc-discord" by
# ~/Library/Application Support/awr-wake/awr-wake.command at login (Terminal may read the T5; launchd jobs may not).
cd "$(dirname "$0")"
while true; do
  /opt/homebrew/bin/node bot.js
  echo "$(date '+%Y-%m-%d %H:%M:%S') bot exited, restarting in 15 s"
  sleep 15
done >> "$HOME/Library/Logs/mc-discord.log" 2>&1
