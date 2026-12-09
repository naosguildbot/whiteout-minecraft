# Whiteout

A modded Minecraft 1.20.1 (Forge 47.4.10) co-op server: an endless blizzard full of wildlife. You spawn alone somewhere
in the snow and have to find the others and survive together. Proximity voice chat, teams and land claims, no creepers.

**Server address:** `vivo-lds.tun.ply.gg` (get whitelisted with `/whitelist add <your name>` in the 2DLarp SMP Discord)

## Get the modpack

Click the green **Code** button → **Download ZIP**, unzip it and open the `modpack` folder. Then either:

- **Modrinth App** (easiest): **+** → Import → pick `modpack/Whiteout 2.0.0.mrpack`. The server is already in its
  multiplayer list.
- **Any other launcher** (CurseForge, Prism, the normal launcher with Forge): make a Minecraft 1.20.1 / Forge 47.4.10
  profile and copy `modpack/mods` and `modpack/config` into its game folder.

Full steps are in [`modpack/HOW TO INSTALL.txt`](modpack/HOW%20TO%20INSTALL.txt).

## Mods

| Mod | Version | Needed by |
|---|---|---|
| [Alex's Mobs](https://modrinth.com/mod/alexs-mobs) | 1.22.9 | everyone |
| [AppleSkin](https://modrinth.com/mod/appleskin) | 2.5.1+mc1.20.1 | everyone |
| [Chunky](https://modrinth.com/mod/chunky) | 1.3.146 | server only |
| [Citadel](https://modrinth.com/mod/citadel) | 2.6.2 | everyone |
| [Embeddium](https://modrinth.com/mod/embeddium) | 0.3.31+mc1.20.1 | players only (optional) |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 1.12.1 | players only (optional) |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | 6.0.1 | everyone |
| [Geckolib](https://modrinth.com/mod/geckolib) | 4.8.2 | everyone |
| [Just Enough Items (JEI)](https://modrinth.com/mod/jei) | 15.20.0.127 | everyone |
| [Lithostitched](https://modrinth.com/mod/lithostitched) | 1.4.12-forge-20.1 | server only |
| [ModernFix](https://modrinth.com/mod/modernfix) | 5.25.1+mc1.20.1 | everyone |
| [Naturalist](https://modrinth.com/mod/naturalist) | 5.0pre2 | everyone |
| [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims) | forge-1.20.1-0.25.8 | everyone |
| [Primal Winter](https://modrinth.com/mod/primal-winter) | 5.0.0 | everyone |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | forge-1.20.1-2.6.27 | everyone |
| [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights) | forge-1.20.1-1.0.10 | players only (optional) |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | forge-1.20.1-1.5.1 | players only (optional) |
| [Tectonic](https://modrinth.com/mod/tectonic) | 3.0.17 | server only |
| [Terralith](https://modrinth.com/mod/terralith) | 2.5.4 | server only |

The server-only ones (terrain and map pre-generation) aren't in `modpack/mods`; players don't need them.

## The rest of this repo

- `discord-bot/` - the 2DLarp SMP Discord bot (/whitelist, /mc, /modpack). `npm install`, then `node bot.js`. It reads
  its Discord token from a file (see its README); no token is included here.
- `whiteout-server/` - the Whiteout server's own pieces: the datapack (random spawns, starter kit, welcome, no
  creepers), the tuned configs (Primal Winter, Chunky), start/stop scripts and the modpack builders.
- `wake-proxy/` - one address for all the servers: routes each player by modpack and wakes sleeping servers.

Passwords, tokens and player lists are left out.
