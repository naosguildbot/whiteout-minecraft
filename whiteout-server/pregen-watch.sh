#!/bin/bash
# Lets the wake proxy put the server to sleep again once Chunky has finished pre-generating the map.
# Started in screen "whiteout-pregen" while .keep-awake exists.
cd "$(dirname "$0")"
until grep -q 'Task finished for minecraft:overworld' logs/latest.log 2>/dev/null; do sleep 60; done
rm -f .keep-awake
echo "$(date '+%Y-%m-%d %H:%M:%S') Chunky finished; removed .keep-awake" >> logs/pregen-watch.log
