# Whiteout 3.0.0

The friends' modded Minecraft server (1.20.1, Forge 47.4.10): **The Christmas Chronicles** from CurseForge without its
quests, in a blizzard that never ends, full of wildlife. You spawn alone somewhere in the snow and have to find the
others. Proximity voice chat, teams and land claims, no creepers.

**Server:** `vivo-lds.tun.ply.gg` (get whitelisted with `/whitelist add <your name>` in the 2DLarp SMP Discord)

## Check the mods

This repo is here so anyone can see exactly what's in the pack before installing it.

- **[MODS.md](MODS.md)** lists all 310 files (300 mods, 6 resource packs, 4 shader packs). Each row links to the
  official CurseForge (and Modrinth, where it exists) page and gives the file's SHA-1, so you can compare it with the
  hash shown there.
- **[mods.json](mods.json)** is the same list as data (SHA-1 and SHA-512 of every file, CurseForge project and file
  IDs).
- **[verify.py](verify.py)** checks an installed copy: `python3 verify.py <instance folder>` hashes everything in
  its `mods`, `resourcepacks` and `shaderpacks` folders and tells you whether each file is the official one, and
  what's missing or extra.
- The packs in [`packs/`](packs) contain no mod files at all, only the list of files to download (`manifest.json`
  for CurseForge, `modrinth.index.json` for Modrinth, both with the hashes the launcher checks) plus configs. The
  launcher downloads every mod straight from CurseForge or Modrinth.

### What changed from The Christmas Chronicles 1.4

- Removed: **FTB Quests**, and FTB XMod Compat and Item Filters, which only the quests use. The pack's quest book config
  is left out too.
- Added: **Primal Winter** (every biome frozen, endless snow) and **Open Parties and Claims** (teams and land claims).
  The server also runs Terralith, Tectonic (+ Lithostitched) for terrain and Chunky for pre-generating the map;
  players don't need those.
- Lionfish API 2.7 instead of the pack's version, which CurseForge no longer serves (L_Ender's Cataclysm needs 2.4 or
  newer). The "Immersive Interfaces - Sophisticated Backpacks" resource pack is left out for the same reason.
- Left out of the download: the pack author's own JourneyMap map (227 MB) and a 391 MB Christmas music resource pack.

## Install

Give Minecraft at least 6 GB of memory (8 is better); it's 300 mods.

- **CurseForge App:** download [`packs/Whiteout 3.0.0.zip`](packs), then My Modpacks → **Create Custom Profile** →
  **Import** → pick the zip.
- **Modrinth App:** download [`packs/Whiteout 3.0.0.mrpack`](packs), then **+** → **Import** → pick it.

The server is already in the multiplayer list. Or get the same files with `/modpack` in the Discord.

## The rest of this repo

- `whiteout-server/` - the server's own pieces: the datapack (random spawns, starter kit, welcome, no creepers),
  tuned configs (Primal Winter, Chunky), start/stop scripts and the pack builders (`client-pack/`).
- `discord-bot/` - the 2DLarp SMP Discord bot (/whitelist, /mc, /modpack). `npm install`, then `node bot.js`. It reads
  its Discord token from a file (see its README); no token is included here.
- `wake-proxy/` - one address for all the servers: routes each player by modpack and wakes sleeping servers.

Passwords, tokens and player lists are left out.
