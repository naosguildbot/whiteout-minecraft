#!/bin/bash
# Looks after a long Chunky pre-generation. Started in screen "whiteout-pregen" while .keep-awake exists.
# - If the server goes down before Chunky has finished (e.g. out of memory), starts it again and restarts the task
#   (chunks that already exist are skipped quickly).
# - If the Mac's internal disk drops under 4 GB free (macOS swap lives there and a big server makes it grow), pauses
#   Chunky, stops the server and gives up, so the Mac doesn't run out of space.
# - Once Chunky reports it is finished, deletes .keep-awake so the wake proxy can put the server to sleep again.
cd "$(dirname "$0")"
note() { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" >> logs/pregen-watch.log; }
running() { screen -list | grep -qE '\.blizzard\s'; }
rcon() { python3 rcon.py .rcon-password "$1" >/dev/null 2>&1; }
free_gb() { df -k /System/Volumes/Data | awk 'NR==2 {printf "%d", $4/1048576}'; }
while [ -f .keep-awake ]; do
  if grep -q 'Task finished for minecraft:overworld' logs/latest.log 2>/dev/null; then
    rm -f .keep-awake
    note "Chunky finished; removed .keep-awake"
    break
  fi
  if [ "$(free_gb)" -lt 4 ]; then
    note "Mac disk down to $(free_gb) GB free; pausing Chunky and stopping the server"
    rcon "chunky pause"; rm -f .keep-awake; ./stop.sh >/dev/null 2>&1
    break
  fi
  if ! running; then
    note "Server is down before the map finished; starting it and restarting Chunky"
    ./start.sh >/dev/null
    for _ in $(seq 1 60); do
      sleep 5
      python3 rcon.py .rcon-password list >/dev/null 2>&1 && break
    done
    for c in "chunky world minecraft:overworld" "chunky worldborder" "chunky start"; do rcon "$c"; done
  fi
  sleep 60
done
