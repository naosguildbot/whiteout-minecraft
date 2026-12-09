#!/bin/bash
# Starts the server in a detached screen session named "blizzard".
# Attach to the console with: screen -r blizzard   (detach again with Ctrl-A then D)
# Normally there is no need: wake-proxy.py starts it when someone joins and stops it once everyone has left.
cd "$(dirname "$0")"
if screen -list | grep -qE '\.blizzard\s'; then
  echo "The server is already running (screen -ls)."
  exit 1
fi
JAVA_HOME="$(/usr/libexec/java_home -v 17)"
screen -dmS blizzard bash -c "caffeinate -i \"$JAVA_HOME/bin/java\" @user_jvm_args.txt @libraries/net/minecraftforge/forge/1.20.1-47.4.10/unix_args.txt nogui 2>&1 | tee -a logs/console.log"
echo "Started. Attach with: screen -r blizzard"
./tunnel.sh
