#!/bin/bash
# Builds "Whiteout <VERSION> - all mods.zip": every mod jar a player needs, the Primal Winter config and the .mrpack,
# with install steps for any launcher (Modrinth App, CurseForge, Prism, the vanilla launcher with Forge).
# Usage: client-pack/make-mods-zip.sh OUTDIR    (run package.sh into the same OUTDIR first, for the .mrpack)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
SERVER="$(dirname "$HERE")"
OUT="$(cd "$1" && pwd)"
VERSION="$(tr -d '[:space:]' < "$HERE/VERSION")"
NAME="Whiteout $VERSION - all mods"
TMP="$(mktemp -d)"
D="$TMP/$NAME"
mkdir -p "$D/mods" "$D/config"
for j in "$SERVER"/mods/*.jar; do
  case "$(basename "$j")" in Chunky-*|Terralith*|tectonic-*|lithostitched-*) ;; *) cp "$j" "$D/mods/";; esac
done
cp "$HERE"/client-only-mods/*.jar "$D/mods/"
cp "$SERVER/config/primalwinter.toml" "$D/config/"
cp "$OUT/Whiteout $VERSION.mrpack" "$D/"
cat > "$D/HOW TO INSTALL.txt" <<TXT
Whiteout $VERSION - Minecraft 1.20.1 with Forge 47.4.10
An endless blizzard full of wildlife. Spawn alone, find each other, survive. Proximity voice chat.

EASIEST: Modrinth App (https://modrinth.com/app)
  1. Open the app, click + (Create an instance), choose "Import", pick "Whiteout $VERSION.mrpack".
  2. Play. The server is already in the multiplayer list as "Whiteout".

ANY OTHER LAUNCHER (CurseForge, Prism, the normal Minecraft launcher with Forge)
  1. Make a Minecraft 1.20.1 profile with Forge 47.4.10.
     CurseForge: My Modpacks > Create Custom Profile > 1.20.1, Forge 47.4.10.
     Normal launcher: install Forge 1.20.1-47.4.10 from https://files.minecraftforge.net, then pick the Forge profile.
  2. Open that profile's game folder (CurseForge: ... > Open Folder; normal launcher: .minecraft).
  3. Copy this zip's "mods" folder and "config" folder into it. Remove any other mods from "mods".
  4. Give Minecraft at least 4 GB of memory.
  5. Multiplayer > Add Server > address:  vivo-lds.tun.ply.gg

BEFORE YOU JOIN
  Get whitelisted: type  /whitelist add <your Minecraft name>  in the 2DLarp SMP Discord.
  The server may be asleep; joining wakes it. If it says it's starting, join again in about 20 seconds.

IN GAME
  V opens the voice chat menu. Caps Lock is push-to-talk.
  ' (apostrophe) opens teams and land claims.
  Sleep in a bed to make it your spawn. Die without one and you wake up somewhere else in the storm.
TXT
rm -f "$OUT/$NAME.zip"
(cd "$TMP" && /usr/bin/zip -qr "$OUT/$NAME.zip" "$NAME")
rm -rf "$TMP"
echo "$OUT/$NAME.zip"
