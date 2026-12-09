#!/bin/bash
# Saves the world and stops the server cleanly.
cd "$(dirname "$0")"
SESSION=$(screen -list | grep -oE '[0-9]+\.blizzard\s' | tr -d '[:space:]')
if [ -z "$SESSION" ]; then
  echo "Server isn't running."
  exit 1
fi
screen -S "$SESSION" -p 0 -X stuff "stop$(printf '\r')"
echo "Stopping..."
while screen -list | grep -q '\.blizzard\s'; do sleep 1; done
echo "Stopped."
