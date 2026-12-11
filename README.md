# Whiteout 3.1.1

The friends' modded Minecraft server (1.20.1, Forge 47.4.10): the environmental side of **The Christmas Chronicles**
(CurseForge) in a blizzard that never ends: biomes, weather, seasons, wildlife and ambience, plus its structures,
monsters and Christmas decorations. You spawn alone somewhere in the snow and have to find the others. Proximity voice
chat, teams and land claims, no creepers.

**Server:** `vivo-lds.tun.ply.gg` (get whitelisted with `/whitelist add <your name>` in the 2DLarp SMP Discord)

## Check the mods

This repo is here so anyone can see exactly what's in the pack before installing it.

- **[MODS.md](MODS.md)** lists all 154 files (147 mods, 3 resource packs, 4 shader packs). Each row links to the
  official CurseForge (and Modrinth, where it exists) page and gives the file's SHA-1, so you can compare it with the
  hash shown there. [MODLIST.txt](MODLIST.txt) is the plain list.
- **[mods.json](mods.json)** is the same list as data (SHA-1 and SHA-512 of every file, CurseForge project and file
  IDs).
- **[verify.py](verify.py)** checks an installed copy: `python3 verify.py <instance folder>` hashes everything in
  its `mods`, `resourcepacks` and `shaderpacks` folders and tells you whether each file is the official one, and
  what's missing or extra.
- The packs in [`packs/`](packs) contain no mod files at all, only the list of files to download (`manifest.json`
  for CurseForge, `modrinth.index.json` for Modrinth, both with the hashes the launcher checks) plus configs. The
  launcher downloads every mod straight from CurseForge or Modrinth.

### What changed from The Christmas Chronicles 1.4

- **3.1.1: lighter fog.** Same mods as 3.1.0. The Complementary shader's snowstorm fog starts much further away
  (Atmospheric Fog Distance 300; it was a whiteout at ~50 blocks, because Primal Winter keeps every biome snowing) and
  Primal Winter's own fog (seen with shaders off) is halved (0.05).
- **3.1.0: only the environmental mods.** Kept: weather, snow and seasons; terrain, biomes and trees; animals and
  creatures; ambient sound and visuals (shaders included); structures and dungeons; monsters and bosses; Christmas
  decorations and winter fun; plus voice chat, teams/claims, JEI, AppleSkin, performance mods and the libraries those
  need. Removed: Create, guns and weapons, furniture and building blocks, storage, food (Farmer's Delight, Croptopia),
  RPG/skills, MCA villagers, The Twilight Forest and Deeper and Darker, and gameplay/UI extras (waystones, map,
  gravestones, carry on and so on). The world was restarted for it.
- Removed since 3.0.0: **FTB Quests**, and FTB XMod Compat and Item Filters, which only the quests use.
- Added: **Primal Winter** (every biome frozen, endless snow) and **Open Parties and Claims** (teams and land claims).
  The server also runs Terralith for terrain and Chunky for pre-generating the map; players don't need those.
- Lionfish API 2.7 instead of the pack's version, which CurseForge no longer serves (L_Ender's Cataclysm needs 2.4 or
  newer).
- Left out of the download: the pack author's own JourneyMap map and a 391 MB Christmas music resource pack.

## Install

### CurseForge App (easiest)

1. Install the [CurseForge App](https://www.curseforge.com/download/app), open it and pick **Minecraft**.
2. Download **[Whiteout 3.1.1.zip](https://github.com/naosguildbot/whiteout-minecraft/raw/main/packs/Whiteout%203.1.1.zip)** (or get it with `/modpack` in the 2DLarp SMP Discord). Don't unzip it.
3. In CurseForge: **My Modpacks** → **Create Custom Profile** (top right) → click **Import** in that window → pick the
   zip.
4. Wait while it downloads the mods (a few minutes). They come straight from CurseForge.
5. Memory: **Settings** (gear, bottom left) → **Minecraft** → **Allocated Memory** → 6 to 8 GB.
6. Click **Play**. The first start takes a few minutes.
7. **Multiplayer** → **Whiteout** is already in the list → **Join Server**.

### Modrinth App

Download **[Whiteout 3.1.1.mrpack](https://github.com/naosguildbot/whiteout-minecraft/raw/main/packs/Whiteout%203.1.1.mrpack)** → in the app click **+** (left bar) → **From file** → pick it.
Memory: the instance's settings → **Java and memory** → 6 to 8 GB.

### Before you join

- Get whitelisted first: `/whitelist add` in the 2DLarp SMP Discord with your Minecraft name.
- If nobody is on, the server wakes up when you join; that takes about 20 seconds. If it says it's waking up, join
  again.
- Already on 3.1.0? It still works, no need to reinstall. 3.1.1 only has lighter fog; to get it in 3.1.0 press **O** →
  **Shader Pack Settings** → **Atmosphere** → **Fog** → **Atmospheric Fog Distance** → 300.
- On 3.0.0 or older? Install this one as a new profile; the old one gets turned away.

### If something goes wrong

- Low FPS: press **K** to turn the shaders off.
- Crashes while starting: give it 8 GB of memory.
- Disconnected with a modpack message: you're on an old pack, install this one.

## Set it up by hand

The [`instance`](instance) folder is a complete game folder with every mod, resource pack, shader pack and config.
Copy it into a Minecraft 1.20.1 / Forge 47.4.10 profile; [its README](instance/README.md) has the steps (two files
are too big for GitHub and link to their official downloads).

<!-- modlist -->
## All mods (147)

- [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) *(players only)*
- [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) *(players only)*
- [Additional Structures](https://modrinth.com/mod/additional-structures)
- [AI Improvements: Performance Tuning](https://modrinth.com/mod/ai-improvements)
- [Alex's Caves](https://modrinth.com/mod/alexs-caves)
- [Alex's Mobs](https://modrinth.com/mod/alexs-mobs)
- [All The Leaks](https://www.curseforge.com/projects/1091339)
- [Alternate Current](https://modrinth.com/mod/alternate-current)
- [Ambient Environment](https://www.curseforge.com/projects/320163) *(players only)*
- [AmbientSounds](https://modrinth.com/mod/ambientsounds) *(players only)*
- [AppleSkin](https://modrinth.com/mod/appleskin)
- [Aquaculture 2](https://modrinth.com/mod/aquaculture)
- [Architectury API](https://modrinth.com/mod/architectury-api)
- [AttributeFix](https://modrinth.com/mod/attributefix)
- [BadOptimizations](https://modrinth.com/mod/badoptimizations) *(players only)*
- [Bagus Lib](https://modrinth.com/mod/bagus-lib)
- [Balm](https://www.curseforge.com/projects/531761)
- [Better Archeology](https://modrinth.com/mod/better-archeology)
- [betterfpsdist mod](https://www.curseforge.com/projects/551520) *(players only)*
- [Boat Break Fix](https://modrinth.com/mod/boat-break-fix)
- [Christmas Culinary & Decorations](https://modrinth.com/mod/christmas-culinary)
- [Christmas Festivity](https://www.curseforge.com/projects/282604)
- [christmasmusicdiscs](https://www.curseforge.com/projects/1135456)
- [chunksending mod](https://www.curseforge.com/projects/831663)
- [Citadel](https://modrinth.com/mod/citadel)
- [Cloth Config API](https://modrinth.com/mod/cloth-config)
- [Clumps](https://www.curseforge.com/projects/256717)
- [Collective](https://modrinth.com/mod/collective)
- [Companions!](https://www.curseforge.com/projects/1300341)
- [Connectivity Mod](https://www.curseforge.com/projects/470193)
- [CorgiLib](https://modrinth.com/mod/corgilib)
- [CoroUtil](https://modrinth.com/mod/coroutil)
- [CreativeCore](https://modrinth.com/mod/creativecore)
- [Critters and Companions](https://modrinth.com/mod/critters-and-companions)
- [Cupboard utilities](https://www.curseforge.com/projects/326652)
- [Curios API](https://modrinth.com/mod/curios)
- [DEUF - Duplicate Entity UUID Fix](https://www.curseforge.com/projects/296646)
- [Dungeon Crawl](https://modrinth.com/mod/dungeoncrawl)
- [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns)
- [Dynamic Lights](https://www.curseforge.com/projects/227874) *(players only)*
- [Dynamic Trees](https://modrinth.com/mod/dynamictrees)
- [Ecologics](https://modrinth.com/mod/ecologics)
- [Embeddium](https://modrinth.com/mod/embeddium) *(players only)*
- [Entity Culling](https://modrinth.com/mod/entityculling) *(players only)*
- [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) *(players only)*
- [Explorify](https://modrinth.com/mod/explorify)
- [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) *(players only)*
- [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) *(players only)*
- [fastasyncworldsave mod](https://www.curseforge.com/projects/951499)
- [FerriteCore](https://modrinth.com/mod/ferrite-core)
- [Framework](https://www.curseforge.com/projects/549225)
- [Frosted Friends](https://modrinth.com/mod/frosted-friends)
- [Geckolib](https://modrinth.com/mod/geckolib)
- [Geophilic](https://modrinth.com/mod/geophilic)
- [GlitchCore](https://www.curseforge.com/projects/955399)
- [Goblin Traders](https://www.curseforge.com/projects/363703)
- [Gpu memory leak fix](https://www.curseforge.com/projects/882495) *(players only)*
- [Hunter's Return](https://modrinth.com/mod/hunters-return)
- [Illager Invasion](https://modrinth.com/mod/illager-invasion)
- [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) *(players only)*
- [It Takes a Pillage](https://modrinth.com/mod/it-takes-a-pillage)
- [Just Enough Items (JEI)](https://modrinth.com/mod/jei)
- [Kiwi 🥝](https://modrinth.com/mod/kiwi)
- [Knight Lib](https://www.curseforge.com/projects/1105855)
- [Kobolds](https://modrinth.com/mod/kobolds)
- [Krypton Reforged](https://www.curseforge.com/projects/549394)
- [L_Ender's Cataclysm](https://modrinth.com/mod/l_enders-cataclysm)
- [Limited Chunkloading](https://www.curseforge.com/projects/456640)
- [Lionfish-API](https://modrinth.com/mod/lionfish-api)
- [Lootintegrations mod](https://www.curseforge.com/projects/580689)
- [lootintegrations_yungs mod](https://www.curseforge.com/projects/1012211)
- [Lootr](https://modrinth.com/mod/lootr)
- [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays)
- [Maiden's MerryMaking](https://www.curseforge.com/projects/430867)
- [ManyIdeas Christmas](https://modrinth.com/mod/manyideas-christmas)
- [ManyIdeas Core](https://modrinth.com/mod/manyideas-core)
- [Medieval Buildings](https://modrinth.com/mod/medieval-buildings)
- [Medieval Buildings [End Edition]](https://modrinth.com/mod/medieval-buildings-end-edition)
- [Medieval Buildings [Nether Edition]](https://modrinth.com/mod/medieval-buildings-nether-edition)
- [memorysettings mod](https://www.curseforge.com/projects/526901) *(players only)*
- [MES - Moog's End Structures](https://modrinth.com/mod/mes-moogs-end-structures)
- [MNS - Moog's Nether Structures](https://modrinth.com/mod/mns-moogs-nether-structures)
- [MOA DECOR: HOLIDAYS](https://www.curseforge.com/projects/920001)
- [Mobtimizations - Entity Performance Fixes](https://modrinth.com/mod/mobtimizations)
- [ModernFix](https://modrinth.com/mod/modernfix)
- [Moog's Structure Lib (moogs_structures)](https://modrinth.com/mod/moogs-structure-lib)
- [Moonlight Lib](https://modrinth.com/mod/moonlight)
- [Mowzie's Mobs](https://modrinth.com/mod/mowzies-mobs)
- [Mutant Monsters](https://modrinth.com/mod/mutant-monsters)
- [MVS - Moog's Voyager Structures](https://modrinth.com/mod/moogs-voyager-structures)
- [Naturalist](https://modrinth.com/mod/naturalist)
- [Neruina](https://www.curseforge.com/projects/851046)
- [NetherPortalFix](https://www.curseforge.com/projects/241160)
- [Oculus](https://modrinth.com/mod/oculus) *(players only)*
- [Oh The Biomes We've Gone](https://modrinth.com/mod/oh-the-biomes-weve-gone)
- [Oh The Trees You'll Grow](https://modrinth.com/mod/oh-the-trees-youll-grow)
- [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims)
- [Placebo](https://modrinth.com/mod/placebo)
- [Platform](https://modrinth.com/mod/platform)
- [Primal Winter](https://modrinth.com/mod/primal-winter)
- [Puzzles Lib](https://modrinth.com/mod/puzzles-lib)
- [Radium](https://modrinth.com/mod/radium)
- [Realm RPG: Fallen Adventurers](https://modrinth.com/mod/realm-rpg-fallen-adventurers)
- [recipeessentials mod](https://www.curseforge.com/projects/907856)
- [Serene Seasons](https://www.curseforge.com/projects/291874)
- [Simple Voice Chat](https://www.curseforge.com/projects/416089)
- [Skiing-forge](https://www.curseforge.com/projects/1260068)
- [Smoothchunk mod](https://www.curseforge.com/projects/582327)
- [Snow Pig [Forge]](https://modrinth.com/mod/snowpig)
- [Snow Under Trees](https://modrinth.com/mod/snow-under-trees)
- [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic)
- [Snowballs Freeze Mobs](https://modrinth.com/mod/snowballs-freeze-mobs)
- [Snowmancy](https://modrinth.com/mod/snowmancy)
- [Snowy](https://modrinth.com/mod/snowy)
- [Snowy Spirit](https://modrinth.com/mod/snowy-spirit)
- [Snowy Tents](https://modrinth.com/mod/snowy-tents)
- [Snuffles](https://modrinth.com/mod/snuffles)
- [Sodium Extras](https://modrinth.com/mod/sodium-extras) *(players only)*
- [Sodium Options API](https://modrinth.com/mod/sodium-options-api) *(players only)*
- [Sound Physics Remastered](https://www.curseforge.com/projects/535489) *(players only)*
- [spark](https://modrinth.com/mod/spark)
- [Stronger Snowballs](https://modrinth.com/mod/stronger-snowballs)
- [Structure Essentials mod](https://www.curseforge.com/projects/832882)
- [Structure Gel API](https://modrinth.com/mod/structure-gel-api)
- [SuperMartijn642's Config Lib](https://modrinth.com/mod/supermartijn642s-config-lib)
- [TerraBlender](https://www.curseforge.com/projects/563928)
- [The Afterdark](https://modrinth.com/mod/the-afterdark)
- [The Orcs](https://www.curseforge.com/projects/976768)
- [Tiny Skeletons](https://modrinth.com/mod/tiny-skeletons)
- [Tumbleweed](https://www.curseforge.com/projects/245028)
- [Vanilla Backport](https://modrinth.com/mod/vanillabackport)
- [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) *(players only)*
- [Wither Skeleton Tweaks](https://modrinth.com/mod/wither-skeleton-tweaks)
- [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) *(players only)*
- [YUNG's API](https://modrinth.com/mod/yungs-api)
- [YUNG's Better Desert Temples](https://modrinth.com/mod/yungs-better-desert-temples)
- [YUNG's Better Dungeons](https://modrinth.com/mod/yungs-better-dungeons)
- [YUNG's Better End Island](https://modrinth.com/mod/yungs-better-end-island)
- [YUNG's Better Jungle Temples](https://modrinth.com/mod/yungs-better-jungle-temples)
- [YUNG's Better Mineshafts](https://modrinth.com/mod/yungs-better-mineshafts)
- [YUNG's Better Nether Fortresses](https://modrinth.com/mod/yungs-better-nether-fortresses)
- [YUNG's Better Ocean Monuments](https://modrinth.com/mod/yungs-better-ocean-monuments)
- [YUNG's Better Strongholds](https://modrinth.com/mod/yungs-better-strongholds)
- [YUNG's Better Witch Huts](https://modrinth.com/mod/yungs-better-witch-huts)
- [YUNG's Bridges](https://modrinth.com/mod/yungs-bridges)
- [YUNG's Extras](https://modrinth.com/mod/yungs-extras)
- [Zombie Variants Overhaul](https://modrinth.com/mod/zombie-variants)

**Resource packs (3):** [Christmas Background Music 1.20-1.20.6](https://www.curseforge.com/projects/1164309), [Christmas Yeti Totem](https://www.curseforge.com/projects/1186539), [Default-Style Christmas Pack](https://modrinth.com/resourcepack/default-style-christmas-pack)

**Shader packs (4):** [BSL Shaders](https://modrinth.com/shader/bsl-shaders), [Complementary Shaders - Reimagined](https://modrinth.com/shader/complementary-reimagined), [Complementary Shaders - Unbound](https://modrinth.com/shader/complementary-unbound), [Pastel Shaders](https://modrinth.com/shader/pastel-shaders)

Server only: Chunky-1.3.146.jar, Terralith_1.20.x_v2.5.4.jar. Same list as plain text: [MODLIST.txt](MODLIST.txt); with SHA-1s: [MODS.md](MODS.md).
<!-- /modlist -->

## The rest of this repo

- `whiteout-server/` - the server's own pieces: the datapack (random spawns, starter kit, welcome, no creepers),
  tuned configs (Primal Winter, Chunky), start/stop scripts and the pack builders (`client-pack/`).
- `discord-bot/` - the 2DLarp SMP Discord bot (/whitelist, /mc, /modpack). `npm install`, then `node bot.js`. It reads
  its Discord token from a file (see its README); no token is included here.
- `wake-proxy/` - one address for all the servers: routes each player by modpack and wakes sleeping servers.

Passwords, tokens and player lists are left out.
