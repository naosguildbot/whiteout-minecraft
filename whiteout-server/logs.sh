#!/bin/bash
# Shows the wake proxy's and the server's logs live, carrying on across server restarts.
#   ./logs.sh        everything the server prints
#   ./logs.sh short  only joins, leaves, chat, deaths, wake-ups, starts, stops and errors
# Ctrl-C stops watching; the server keeps running.
cd "$(dirname "$0")"
FILES=("$HOME/Library/Logs/awr-wake.log" logs/latest.log)
if [ "$1" = short ]; then
  tail -n 20 -F "${FILES[@]}" | grep --line-buffered -E \
    "==>|joined the game|left the game|]: <[^>]+>|was slain|died|drowned|froze|fell|blew up|burned|starved|is joining|waking|Starting |is up, letting|Nobody on |Stopped|tried to join|modpack check|Done \(|Stopping the server|ERROR|Exception"
else
  tail -n 20 -F "${FILES[@]}"
fi
