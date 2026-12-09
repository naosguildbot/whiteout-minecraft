#!/bin/bash
# Builds the Whiteout client modpack, its mod list and a source-code zip from what the server has right now.
# Usage: client-pack/package.sh OUTDIR    (the Discord bot's /modpack runs this; prints the .mrpack path)
# After changing mods, bump VERSION so the Modrinth App treats the new pack as an update.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
SERVER="$(dirname "$HERE")"
GAMES="$(dirname "$SERVER")"
OUT="$1"
mkdir -p "$OUT"
rm -f "$OUT"/*.mrpack "$OUT"/*.zip "$OUT"/mods.json "$OUT"/MODS.md "$OUT"/MODLIST.txt
VERSION="$(tr -d '[:space:]' < "$HERE/VERSION" 2>/dev/null || true)"
VERSION="${VERSION:-1.0.0}"
if [ -d "$HERE/christmas" ]; then
  # 3.x: The Christmas Chronicles without quests + Whiteout's mods, as a CurseForge zip and a Modrinth pack
  /usr/bin/python3 "$HERE/build_christmas_pack.py" "$SERVER" "$OUT" "$VERSION" >/dev/null
  PACK="$OUT/Whiteout $VERSION.zip"
else
  PACK="$OUT/Whiteout $VERSION.mrpack"
  /usr/bin/python3 "$HERE/build_mrpack.py" "$SERVER" "$HERE/client-only-mods" "$PACK" "$VERSION" "$OUT/mods.json" >/dev/null
fi

# Source: everything written for this setup, without passwords, tokens or player lists
TMP="$(mktemp -d)"
R="$TMP/whiteout-source"
mkdir -p "$R/discord-bot" "$R/whiteout-server/client-pack" "$R/whiteout-server/config/legendarysurvivaloverhaul" \
  "$R/whiteout-server/config/chunky" "$R/wake-proxy"
cp "$GAMES"/discord-bot/{bot.js,package.json,package-lock.json,run.sh,README.md} "$R/discord-bot/"
cp "$SERVER"/{README.md,start.sh,stop.sh,logs.sh,pregen-watch.sh} "$R/whiteout-server/"
cp -R "$SERVER/whiteout-datapack" "$R/whiteout-server/"
cp "$HERE"/{build_mrpack.py,build_christmas_pack.py,make_instance.py,verify.py,package.sh,VERSION} "$R/whiteout-server/client-pack/"
cp "$SERVER/config/primalwinter.toml" "$R/whiteout-server/config/"
if ls "$SERVER"/mods/legendarysurvivaloverhaul*.jar >/dev/null 2>&1; then
  cp "$SERVER/config/legendarysurvivaloverhaul/legendarysurvivaloverhaul-common.toml" "$R/whiteout-server/config/legendarysurvivaloverhaul/"
else
  rmdir "$R/whiteout-server/config/legendarysurvivaloverhaul"
fi
cp "$SERVER/config/chunky/config.json" "$R/whiteout-server/config/chunky/"
cp "$GAMES"/wake-proxy/{wake-proxy.py,capture-modlist.py,README.md} "$R/wake-proxy/"
cat > "$R/README.md" <<'TXT'
# Whiteout source

- `discord-bot/` - the 2DLarp SMP Discord bot (/whitelist, /mc, /modpack). `npm install`, then `node bot.js`. It reads
  its Discord token from a file (see its README); no token is included here.
- `whiteout-server/` - the Whiteout server's own pieces: the datapack (random spawns, starter kit, welcome), the tuned
  configs (Primal Winter, Chunky), start/stop scripts and the modpack builder.
  The mods themselves come from CurseForge and Modrinth (MODS.md lists every file with its SHA-1).
- `wake-proxy/` - one address for all the servers: routes each player by modpack and wakes sleeping servers.

Passwords, tokens and player lists are left out.
TXT
if grep -rIqE 'rcon[.]password=|secret[_]key|[A-Za-z0-9_-]{24}\.[A-Za-z0-9_-]{6}\.[A-Za-z0-9_-]{27}' "$R"; then
  rm -rf "$TMP"; echo "A secret ended up in the source bundle; not zipping it" >&2; exit 1
fi
(cd "$TMP" && /usr/bin/zip -qr "$OUT/whiteout-source.zip" whiteout-source)
rm -rf "$TMP"
echo "$PACK"
