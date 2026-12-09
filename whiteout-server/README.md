# Whiteout server

A custom Forge 1.20.1-47.4.10 modpack: co-op survival in a blizzard that never stops, full of wildlife. Players spawn
alone at random spots on the map and have to find each other and team up.

Built 2026-12-08 with guns, weapons and realistic survival mechanics. On 2026-12-09 the user asked for "just weather and
animals", so version 2.0.0 keeps only the blizzard and the wildlife (plus voice, teams and the terrain), and creepers
are gone.

## What's in it (2.0.0)

| Mod | What it does here |
|---|---|
| Primal Winter 5.0.0 | Every overworld biome is frozen and it snows forever, with fog and wind. `/weather` is disabled. The Nether and End are normal. Also adds polar bears and strays to every biome. |
| Alex's Mobs 1.22.9, Naturalist 5.0pre2 | Wildlife: moose, bears, deer, snow leopards, wolves and much more. |
| Simple Voice Chat 2.6.27 | Proximity voice (48 blocks), plus group calls for teams. |
| Open Parties and Claims 0.25.8 | Teams ("parties"), allies, and land claims that protect a base. `'` opens its menu. |
| JEI, AppleSkin, ModernFix, FerriteCore | Recipes, food info, performance. |
| Terralith 2.5.4, Tectonic 3.0.17 (+ Lithostitched 1.4.12) | Server only (players don't need them): ~95 extra biomes and much bigger terrain (mountain ranges, valleys, continents). Primal Winter freezes those biomes too. The world was generated with them, so they have to stay. |
| Chunky 1.3.146 | Server only, for pre-generating the map. `continueOnRestart` is on. |

The client pack adds Embeddium, Entity Culling, Dynamic Lights (held torches light up the area) and Sound Physics
Remastered (voices echo in caves and get muffled behind walls).

Removed in 2.0.0 (jars in `old-mods/removed-2026-12-09/`): TaCZ guns, Spartan Weaponry, Legendary Survival Overhaul
(temperature, thirst, body damage), No Tree Punching, Farmer's Delight, Hardcore Revival (+ Balm), Corpse, Comforts.
The world was kept: on load Forge dropped their ~1100 registry entries, so their blocks and items vanished (e.g. wild
cabbages and loose rocks that had generated). Their config files are still in `config/` and do nothing.
`config/legendarysurvivaloverhaul/legendarysurvivaloverhaul-common.toml` still has the cold tuning from 1.0.0 in case
it comes back.

## The rules of this world

- `whiteout-datapack/` (installed as `world/datapacks/whiteout`):
  - A new player is dropped at a random spot up to 1200 blocks from 0 0 (`spreadplayers`) with a starter kit
    (leather "Worn Parka", 4 torches, 4 bread) and a welcome message.
  - Someone who dies without a bed respawns at a new random spot. With a bed they respawn at it.
  - **No creepers:** `forge/biome_modifier/no_creepers.json` removes them from every overworld biome's spawns (applies
    when the server starts), and `tick.mcfunction` kills any that turn up anyway.
  - Edit the kit in `functions/kit.mcfunction`, the spread radius in `functions/scatter.mcfunction`, copy the folder
    into `world/datapacks/whiteout` and run `/reload` (a biome modifier change needs a restart).
- World border: 16000 × 16000 around 0 0 (the biggest the T5 has room to pre-generate: ~1 million chunks, ~15 GB).
  Chunky pre-generates all of it. While it runs, `.keep-awake` in this folder stops the wake proxy from putting the
  server to sleep; `pregen-watch.sh` (screen `whiteout-pregen`) deletes that file when Chunky reports it is finished.
  `chunky progress` in the console shows how far it is.
  - The first run (2026-12-08 21:41) crashed at 67% on 2026-12-09 03:48 with `OutOfMemoryError: Java heap space`
    after ~6 hours / 672k chunks in one go at `-Xmx5G`, before Chunky had saved its task. It was restarted at 16:38
    (already generated chunks are skipped at thousands per second). For a pre-generation this long, restart the server
    every few hundred thousand chunks.
- The first world (vanilla terrain, 4000 border, ~5 minutes played) is in `world-old-vanilla-terrain`; delete it
  once nobody wants it.
- Normal difficulty, keepInventory off, PvP on, 50% of players asleep skips the night.

## Joining

1. Get the pack: `/modpack` in the 2DLarp SMP Discord, or `Whiteout 2.0.0.mrpack` in this folder. Modrinth App →
   **+** → Import from file. It includes the server in the multiplayer list.
2. Multiplayer → Whiteout (`vivo-lds.tun.ply.gg`). The wake proxy sends players with this pack here, and tells anyone
   still on 1.0.0 to update.
3. Not whitelisted yet: `/whitelist add` in the Discord.
4. Voice: V opens Simple Voice Chat's menu, Caps Lock is push-to-talk.

## Running it

It runs itself, like the others: `~/games/wake-proxy/wake-proxy.py` sends players with this pack to 127.0.0.1:25573,
starts the server when a whitelisted player joins (it takes about 15 s) and stops it after 5 minutes with nobody on.
- The whitelist is on (`/whitelist add` in the Discord, or `python3 rcon.py .rcon-password "whitelist add <name>"`).
- `./start.sh` / `./stop.sh` (screen `blizzard`), `./logs.sh` to watch.
- RCON 127.0.0.1:25578, password in `.rcon-password`. Memory `-Xms2G -Xmx5G` (`user_jvm_args.txt`).
- If the mods change: bump `client-pack/VERSION` (the Discord bot's `/modpack` builds the new pack by itself) and
  refresh the wake proxy's lists (its README). The wake proxy's list for this server leaves out the server-only mods
  (Chunky, Terralith, Tectonic, Lithostitched) on purpose: players' games never have them. Its `outdated` set
  (`wake-proxy.py`, `main()`) lists mods only the old pack had, so old games get an "update" message.
- `old-mods/`: the CurseForge build of Corpse 1.0.23 that came from the AWR pack, and the mods removed in 2.0.0.

## Voice chat

Simple Voice Chat listens on 127.0.0.1:24455 (the zombie server has 24454, so both can run at once). The playit tunnel
"Whiteout voice chat" (`lr-atom.tun.ply.gg:54879`, a "rust" UDP preset like the zombie one) forwards to it;
`voice_host` in `config/voicechat/voicechat-server.properties` tells clients that address.

## Building the client pack

`client-pack/package.sh OUTDIR` builds `Whiteout <VERSION>.mrpack`, `mods.json` and `whiteout-source.zip` from what
`mods/` has right now (the Discord bot's `/modpack` runs it into `~/games/discord-bot/modpack-out/`). The pack lists
every jar in `mods/` except the server-only ones, looked up on Modrinth by SHA-1 so the app downloads them, plus the
client-only jars in `client-pack/client-only-mods/` and `config/primalwinter.toml` (its fog and snow settings are
client side). A jar that isn't on Modrinth gets bundled instead.

`client-pack/make-mods-zip.sh OUTDIR` (after `package.sh OUTDIR`) builds `Whiteout <VERSION> - all mods.zip`: every jar
a player needs, `config/primalwinter.toml`, the `.mrpack` and `HOW TO INSTALL.txt`, for friends on CurseForge, Prism or
the vanilla launcher. Too big for Discord (45 MB), so it's shared through Google Drive. The current build is in
`client-pack/dist/`.
