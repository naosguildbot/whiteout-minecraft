# Whiteout server

Forge 1.20.1-47.4.10. Co-op survival in a blizzard that never stops. Players spawn alone at random spots on the map
and have to find each other and team up.

History:
- 1.0.0 (2026-12-08): a custom pack with guns, weapons and realistic survival mechanics.
- 2.0.0 (2026-12-09): "just weather and animals": only the blizzard and wildlife, plus voice, teams and terrain; no
  creepers.
- **3.0.0 (2026-12-09)**: a friend wanted The Christmas Chronicles (CurseForge, 312 mods) without its quests, and the
  user asked to merge it into Whiteout with a fresh world. Now: The Christmas Chronicles 1.4 minus FTB Quests / FTB
  XMod Compat / Item Filters, plus Primal Winter, Open Parties and Claims, Terralith and Chunky. 249 jars on the server; players get 300 mods + 6 resource packs + 4 shader packs.

- **3.1.0 (2026-12-09 21:20)**: the user asked to keep only the environmental mods. Kept (147 player mods, 127 server
  jars): weather/snow/seasons, terrain/biomes/trees, animals, ambience + shaders, and, by the user's choice,
  structures/dungeons, monsters/bosses and Christmas decor/winter fun; plus voice chat, OPAC, JEI, AppleSkin,
  performance mods and required libraries. Removed: Create, weapons/guns, furniture/building, storage, food, RPG,
  MCA, Twilight Forest, Deeper and Darker, gameplay/UI extras, the Immersive Interfaces resource packs. The list is
  `client-pack/christmas/keep.txt` (build_christmas_pack.py packs only those files). Curios API is in it because
  L_Ender's Cataclysm crashes without it although it doesn't declare it. Removed jars: `old-mods/removed-3.1/`. The
  world was restarted again (nobody had joined). The wake proxy tells 3.0.0 games to update (its `outdated` set).

## Mods (3.0.0, before the 3.1.0 trim)

- Every player file, with its official page and SHA-1: `~/games/discord-bot/modpack-out/MODS.md` (also the GitHub
  repo, https://github.com/naosguildbot/whiteout-minecraft).
- Server-side set = the pack's jars minus 53 client-only ones (the ones Modrinth marks server "unsupported", plus this
  hand list of client-only mods: Controlling, Searchables, Catalogue, Better FPS Distance,
  Clean Swing, Clickable Advancements, Client Crafting, GPU memleak fix, Dynamic Lights, Memory Settings, Sound
  Physics, Ambient Environment, FancyMenu/Konkrete/Melody), plus Whiteout's own (Primal Winter, OPAC, Terralith,
  Chunky). Where both had a mod (Alex's Mobs, JEI, Voice Chat 2.6.9, ...) the pack's version
  is used so players' games match.
- The 2.0.0 jars are in `old-mods/whiteout-2.0/`, its configs in `config-whiteout-2.0/`, its world in
  `world-whiteout-2.0/` (75% of the 16000 map generated; ErikTrollz's and AerialDad14's things are there).
- Known harmless startup errors: ~40 broken recipes/tags inside the pack itself (optional items that don't exist).
- Terrain: **Terralith only**. Tectonic (+ Lithostitched) was in the first 3.0.0 world but people had problems with
  it, so on 2026-12-09 18:50 it was removed (jars in `old-mods/removed-tectonic/`) and the world started over (nobody
  had joined it). JJThunder To The Max was considered: its world is 2096 blocks tall, too big to pre-generate on the T5.
- Biomes: Terralith, Biomes We've Gone, Alex's Caves and vanilla all generate together (TerraBlender), and Primal
  Winter freezes all of them (`/weather` is disabled, villages are snowy).

## The pack's files

`client-pack/christmas/` caches the original `pack.zip` (The Christmas Chronicles V1.4, 506 MB), every file it lists
(`files/`, downloaded from CurseForge's public download links, with `files/index.json`), `classify.json` (which jars
are client-only) and `meta/manifest.json`. Two of the pack's files are no longer on CurseForge: Lionfish API (replaced
with 2.7, checked identical on CurseForge and Modrinth; Cataclysm needs 2.4+) and the "Immersive Interfaces -
Sophisticated Backpacks" resource pack (left out).

`client-pack/package.sh OUTDIR` (the Discord bot's `/modpack`) runs `build_christmas_pack.py`, which writes:
- `Whiteout <VERSION>.zip` - CurseForge App: Create Custom Profile → Import.
- `Whiteout <VERSION>.mrpack` - Modrinth App: + → Import. Mods on Modrinth download from there, the rest from
  CurseForge's CDN.
- `mods.json` / `MODS.md` - every file with side, SHA-1/SHA-512 and official pages. `client-pack/verify.py` checks
  an install against `mods.json`.
- `MODLIST.txt` - every mod as plain text (`/modpack` attaches it).
- `make_instance.py SERVER_DIR PACK_OUT_DIR DEST` builds a ready-to-copy game folder with every file (checked against
  its SHA-1) + the pack's configs; the GitHub repo's `instance/` is made with it. Files over 95 MB (Cataclysm,
  Christmas Background Music) are left out and linked to their official downloads, because of GitHub's 100 MB limit.
- Neither pack contains jars (under 1 MB each). Left out of the overrides: the quest configs, the pack author's own
  JourneyMap map (227 MB), a 391 MB music resource pack, unpacked duplicate shaders.

## The rules of this world

- `whiteout-datapack/` (installed as `world/datapacks/whiteout`):
  - A new player is dropped at a random spot up to 1200 blocks from 0 0 (`spreadplayers`) with a starter kit
    (leather "Worn Parka", 4 torches, 4 bread) and a welcome message. (The pack's StartInv mod also gives 15 s of
    immortality.)
  - Someone who dies without a bed respawns at a new random spot. With a bed they respawn at it.
  - **No creepers:** `forge/biome_modifier/no_creepers.json` removes them from every overworld biome's spawns, and
    `tick.mcfunction` kills any that turn up anyway.
- World border: 16000 × 16000 around 0 0, spawn 0 77 0, 50% of players asleep skips the night.
- Pre-generation (Chunky): **running since 2026-12-09 21:31** for 3.1.0 (~22 chunks/s at the start, ~12 h).
  `pregen-watch.sh` now also pauses Chunky and stops the server if the Mac's internal disk drops under 4 GB free
  (see `logs/pregen-watch.log`). History: The first 3.0.0 attempt (17:47) was paused at 0.5% because the Mac's
  internal disk was full and the 8 GB server pushed macOS into 6.7 GB of swap, which lives on that disk. Memory is now
  `-Xms2G -Xmx6G` and `continueOnRestart` is off. Until it runs, land generates as players explore (a bit of lag at
  the edges). To pre-generate when the Mac has room and nobody needs it: `touch .keep-awake`, start the server, then
  `chunky world minecraft:overworld`, `chunky worldborder`, `chunky start`, and
  `screen -dmS whiteout-pregen ./pregen-watch.sh` (restarts the server if it dies before the map is done; deletes
  `.keep-awake` when finished). Watch `sysctl vm.swapusage` and `df -h /` while it runs.
- Normal difficulty, keepInventory off, PvP on.

## Running it

It runs itself, like the others: `~/games/wake-proxy/wake-proxy.py` sends players with this pack to 127.0.0.1:25573,
starts the server when a whitelisted player joins (2-3 minutes with this many mods) and stops it after 5 minutes with
nobody on. Players with an older Whiteout pack get the proxy's "join with one of these modpacks" message.
- The whitelist is on (`/whitelist add` in the Discord, or `python3 rcon.py .rcon-password "whitelist add <name>"`).
- `./start.sh` / `./stop.sh` (screen `blizzard`), `./logs.sh` to watch.
- RCON 127.0.0.1:25578, password in `.rcon-password`.
- If the mods change: bump `client-pack/VERSION`, update `build_christmas_pack.py`, and refresh the wake proxy's lists
  (its README; capture from an offline copy). Its list for this server leaves out the server-only mods (Chunky,
  Terralith) on purpose.

## Voice chat

Simple Voice Chat listens on 127.0.0.1:24455 (the zombie server has 24454, so both can run at once). The playit tunnel
"Whiteout voice chat" (`lr-atom.tun.ply.gg:54879`, a "rust" UDP preset like the zombie one) forwards to it;
`voice_host` in `config/voicechat/voicechat-server.properties` tells clients that address.
