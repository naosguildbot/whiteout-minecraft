#!/bin/bash
# Looks after a long Chunky pre-generation. Started in screen "whiteout-pregen" while .keep-awake exists.
# - If the server goes down before Chunky has finished (e.g. out of memory), starts it again and restarts the task
#   (chunks that already exist are skipped quickly).
# - Once Chunky reports it is finished, deletes .keep-awake so the wake proxy can put the server to sleep again.
cd "$(dirname "$0")"
note() { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" >> logs/pregen-watch.log; }
running() { screen -list | grep -qE '\.blizzard\s'; }
while [ -f .keep-awake ]; do
  if grep -q 'Task finished for minecraft:overworld' logs/latest.log 2>/dev/null; then
    rm -f .keep-awake
    note "Chunky finished; removed .keep-awake"
    break
  fi
  if ! running; then
    note "Server is down before the map finished; starting it and restarting Chunky"
    ./start.sh >/dev/null
    for _ in $(seq 1 60); do
      sleep 5
      python3 rcon.py .rcon-password list >/dev/null 2>&1 && break
    done
    for c in "chunky world minecraft:overworld" "chunky worldborder" "chunky start"; do
      python3 rcon.py .rcon-password "$c" >/dev/null 2>&1
    done
  fi
  sleep 60
done
