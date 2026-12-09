# Whiteout server

A custom Forge 1.20.1-47.4.10 modpack built on 2026-12-08: co-op survival in a blizzard that never stops. Players
spawn alone at random spots on the map and have to find each other, team up and stay warm.

## What's in it

| Mod | What it does here |
|---|---|
| Primal Winter 5.0.0 | Every overworld biome is frozen and it snows forever, with fog and wind. `/weather` is disabled. The Nether and End are normal. |
| Legendary Survival Overhaul 2.2.29 | Body temperature, thirst (purify water or get sick), wetness, and damage to separate body parts (bandages, splints). No natural regeneration: heal with bandages, herbs, sleep. Coordinates are hidden from F3; using a compass shows them. |
| Alex's Mobs 1.22.9, Naturalist 5.0pre2 | Wildlife: moose, bears, deer, snow leopards, wolves and more. Primal Winter also adds polar bears and strays everywhere. |
| TaCZ 1.1.7 | Guns, crafted at a Gun Smith Table. |
| Spartan Weaponry 3.1.3 | Spears, halberds, throwing weapons and other melee weapons. |
| No Tree Punching 7.1.0 | You can't punch trees: knap flint, make flint tools first. |
| Farmer's Delight 1.2.9 | Cooking; the stove counts as a heat source. |
| Simple Voice Chat 2.6.27 | Proximity voice (48 blocks), plus group calls for teams. |
| Open Parties and Claims 0.25.8 | Teams ("parties"), allies, and land claims that protect a base. `'` opens its menu. |
| Hardcore Revival 12.0.9 | Instead of dying you're knocked out for 2 minutes and a teammate can revive you. |
| Corpse 1.0.23 | Your items stay on your body where you died; anyone can loot it. |
| Comforts 6.4.0 | Sleeping bags and hammocks for sleeping away from home (they don't set your spawn). |
| JEI, AppleSkin, ModernFix, FerriteCore | Recipes, food info, performance. |
| Terralith 2.5.4, Tectonic 3.0.17 (+ Lithostitched 1.4.12) | Server only (clients don't need them): ~95 extra biomes and much bigger terrain (mountain ranges, valleys, continents). Primal Winter freezes those biomes too. |
| Chunky 1.3.146 | Server only, for pre-generating the map. `continueOnRestart` is on. |

The client pack adds Embeddium, Entity Culling, Dynamic Lights (held torches light up the area) and Sound Physics
Remastered (voices echo in caves and get muffled behind walls).

## The rules of this world

- `whiteout-datapack/` (installed as `world/datapacks/whiteout`):
  - A new player is dropped at a random spot up to 1200 blocks from 0 0 (`spreadplayers`) with a starter kit
    (leather "Worn Parka", campfire, flint axe, compass, 4 torches, 4 bread, 3 purified water, 1 bandage) and a
    welcome message.
  - Someone who dies without a bed respawns at a new random spot. With a bed they respawn at it.
  - Edit the kit in `functions/kit.mcfunction`, the spread radius in `functions/scatter.mcfunction`, copy the folder
    into `world/datapacks/whiteout` and run `/reload`.
- World border: 16000 × 16000 around 0 0 (the biggest the T5 has room to pre-generate: ~1 million chunks, ~15 GB).
  Chunky pre-generates all of it, started 2026-12-08 21:41, ~5.5 hours. `chunky progress` in the console shows how far
  it is. While it runs, `.keep-awake` in this folder stops the wake proxy from putting the server to sleep;
  `pregen-watch.sh` (screen `whiteout-pregen`) deletes that file when Chunky reports it is finished.
- The first world (vanilla terrain, 4000 border, ~5 minutes played) is in `world-old-vanilla-terrain`; delete it
  once nobody wants it.
- Normal difficulty, keepInventory off, PvP on, 50% of players asleep skips the night.

### Cold (config/legendarysurvivaloverhaul/legendarysurvivaloverhaul-common.toml)

Body temperature runs 0 to 40: below 10 you shiver and get hungry faster, at 5 or below you take hypothermia damage
(on normal difficulty it stops at half a heart, like starving). Changed from the mod's defaults (originals in
`legendarysurvivaloverhaul-common.toml.default`):

| Setting | Default | Here | Why |
|---|---|---|---|
| Biome Temperature Multiplier | 16 | 12 | Primal Winter makes every biome as cold as a frozen ocean; at 16 nothing short of a fire would do |
| Snow Temperature Modifier | -6 | -5 | Same |
| Player Huddling Modifier / Radius | 0.5 / 1 | 2.5 / 4 | Standing near teammates warms you up: +2.5 per player within 4 blocks |
| Temperature Immunity On First Spawn | 1800 ticks | 6000 (5 min) | Time to find shelter after being dropped somewhere |
| Temperature Immunity On Death | 1800 | 3600 (3 min) | Same after a random respawn |

Roughly: outside with no armor you shiver by day and freeze at night. Under a roof, out of the snow, with a campfire,
you're fine. Caves are warmer. Leather armor, LSO's snow armor and warming coats (sewing table) all help.

## Joining

1. Install `Whiteout 1.0.0.mrpack` (in this folder) with the Modrinth App: File → Add instance → From file, or open
   the file with the Modrinth App and click Install. It includes the server in the multiplayer list.
2. Multiplayer → Whiteout (`vivo-lds.tun.ply.gg`). The wake proxy sends players with this pack here.
3. Voice: V opens Simple Voice Chat's menu, Caps Lock is push-to-talk.

## Running it

It runs itself, like the others: `~/games/wake-proxy/wake-proxy.py` sends players with this pack to 127.0.0.1:25573,
starts the server when a whitelisted player joins (it takes about 15 s) and stops it after 5 minutes with nobody on.
- The whitelist is on: AerialDad14 and namecoma (`python3 rcon.py .rcon-password "whitelist add <name>"`).
- `./start.sh` / `./stop.sh` (screen `blizzard`), `./logs.sh` to watch.
- RCON 127.0.0.1:25578, password in `.rcon-password`. Memory `-Xms2G -Xmx5G` (`user_jvm_args.txt`).
- If the mods change, rebuild the client pack and refresh the wake proxy's lists (its README). Exception: the
  terrain mods were added after the lists were captured and left out of them on purpose: they're server-only, so
  players' games don't have them and their channels never reach the modpack check.
- `old-mods/`: the CurseForge build of Corpse 1.0.23 that came from the AWR pack, swapped for the Modrinth build so
  the client pack can download it.

## Voice chat

Simple Voice Chat listens on 127.0.0.1:24455 (the zombie server has 24454, so both can run at once). The playit tunnel
"Whiteout voice chat" (`lr-atom.tun.ply.gg:54879`, a "rust" UDP preset like the zombie one) forwards to it;
`voice_host` in `config/voicechat/voicechat-server.properties` tells clients that address.

## Rebuilding the client pack

After changing mods or the configs players need (`config/primalwinter.toml`, `config/legendarysurvivaloverhaul/`):

    python3 client-pack/build_mrpack.py . client-pack/client-only-mods "Whiteout 1.0.0.mrpack"

It lists every jar in `mods/` except Chunky, looked up on Modrinth by SHA-1 so the app downloads them, plus the
client-only jars in `client-pack/client-only-mods/`. A jar that isn't on Modrinth gets bundled instead: Legendary
Survival Overhaul 2.2.29 (MIT license). Bump `versionId` in the script so the app sees an update.
