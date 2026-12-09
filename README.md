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
  The server also runs Terralith for terrain and Chunky for pre-generating the map; players don't need those.
- Lionfish API 2.7 instead of the pack's version, which CurseForge no longer serves (L_Ender's Cataclysm needs 2.4 or
  newer). The "Immersive Interfaces - Sophisticated Backpacks" resource pack is left out for the same reason.
- Left out of the download: the pack author's own JourneyMap map (227 MB) and a 391 MB Christmas music resource pack.

## Install

Give Minecraft at least 6 GB of memory (8 is better); it's 300 mods.

- **CurseForge App:** download [`packs/Whiteout 3.0.0.zip`](packs), then My Modpacks → **Create Custom Profile** →
  **Import** → pick the zip.
- **Modrinth App:** download [`packs/Whiteout 3.0.0.mrpack`](packs), then **+** → **Import** → pick it.

The server is already in the multiplayer list. Or get the same files with `/modpack` in the Discord.

## Set it up by hand

The [`instance`](instance) folder is a complete game folder with every mod, resource pack, shader pack and config.
Copy it into a Minecraft 1.20.1 / Forge 47.4.10 profile; [its README](instance/README.md) has the steps (two files
are too big for GitHub and link to their official downloads).

<!-- modlist -->
## All mods (300)

- [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) *(players only)*
- [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) *(players only)*
- [Additional Structures](https://modrinth.com/mod/additional-structures)
- [AddonsLib](https://modrinth.com/mod/addonslib)
- [Adorable Eggs](https://modrinth.com/mod/adorable-eggs)
- [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) *(players only)*
- [AI Improvements: Performance Tuning](https://modrinth.com/mod/ai-improvements)
- [Alex's Caves](https://modrinth.com/mod/alexs-caves)
- [Alex's Delight](https://www.curseforge.com/projects/556448)
- [Alex's Mobs](https://modrinth.com/mod/alexs-mobs)
- [All The Leaks](https://www.curseforge.com/projects/1091339)
- [Alternate Current](https://modrinth.com/mod/alternate-current)
- [Ambient Environment](https://www.curseforge.com/projects/320163) *(players only)*
- [AmbientSounds](https://modrinth.com/mod/ambientsounds) *(players only)*
- [Amendments](https://modrinth.com/mod/amendments)
- [AppleSkin](https://modrinth.com/mod/appleskin)
- [Aquaculture 2](https://modrinth.com/mod/aquaculture)
- [Architectury API](https://modrinth.com/mod/architectury-api)
- [Artifacts](https://modrinth.com/mod/artifacts)
- [Athena](https://modrinth.com/mod/athena-ctm) *(players only)*
- [AttributeFix](https://modrinth.com/mod/attributefix)
- [AzureLib](https://modrinth.com/mod/azurelib)
- [BadOptimizations](https://modrinth.com/mod/badoptimizations) *(players only)*
- [Bagus Lib](https://modrinth.com/mod/bagus-lib)
- [Balm](https://www.curseforge.com/projects/531761)
- [Bartering Station](https://modrinth.com/mod/bartering-station)
- [Beautiful Enchanted Books [MOD EDITION]](https://modrinth.com/mod/beautiful-enchanted-books-mod-edition)
- [Beautiful Potions [MOD EDITION]](https://modrinth.com/mod/beautiful-potions-mod-edition)
- [Better Advancements](https://modrinth.com/mod/better-advancements) *(players only)*
- [Better Animations Collection](https://modrinth.com/mod/better-animations-collection) *(players only)*
- [Better Archeology](https://modrinth.com/mod/better-archeology)
- [Better Burning](https://modrinth.com/mod/better-burning)
- [Better Pickaxe Trims](https://modrinth.com/mod/better-pickaxe-trims)
- [Better Third Person](https://modrinth.com/mod/better-third-person) *(players only)*
- [BetterF3](https://modrinth.com/mod/betterf3) *(players only)*
- [betterfpsdist mod](https://www.curseforge.com/projects/551520) *(players only)*
- [Boat Break Fix](https://modrinth.com/mod/boat-break-fix)
- [Bookshelf](https://modrinth.com/mod/bookshelf-lib)
- [BOZOID](https://www.curseforge.com/projects/885449)
- [Carry On](https://modrinth.com/mod/carry-on)
- [Catalogue](https://www.curseforge.com/projects/459701) *(players only)*
- [CerbonsApi](https://www.curseforge.com/projects/955605)
- [Chat Heads](https://modrinth.com/mod/chat-heads) *(players only)*
- [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) *(players only)*
- [Chipped](https://modrinth.com/mod/chipped)
- [Christmas Culinary & Decorations](https://modrinth.com/mod/christmas-culinary)
- [Christmas Festivity](https://www.curseforge.com/projects/282604)
- [christmasmusicdiscs](https://www.curseforge.com/projects/1135456)
- [chunksending mod](https://www.curseforge.com/projects/831663)
- [Citadel](https://modrinth.com/mod/citadel)
- [Clean Swing Through Grass](https://www.curseforge.com/projects/915308) *(players only)*
- [clickadv mod](https://www.curseforge.com/projects/511733) *(players only)*
- [clientcrafting mod](https://www.curseforge.com/projects/888790) *(players only)*
- [Cloth Config API](https://modrinth.com/mod/cloth-config)
- [Clumps](https://www.curseforge.com/projects/256717)
- [Collective](https://modrinth.com/mod/collective)
- [Comforts](https://modrinth.com/mod/comforts)
- [Companions!](https://www.curseforge.com/projects/1300341)
- [Configured](https://www.curseforge.com/projects/457570)
- [Connected Glass](https://modrinth.com/mod/connected-glass)
- [Connectivity Mod](https://www.curseforge.com/projects/470193)
- [Controlling](https://www.curseforge.com/projects/250398) *(players only)*
- [Corail Tombstone](https://www.curseforge.com/projects/243707)
- [CorgiLib](https://modrinth.com/mod/corgilib)
- [CoroUtil](https://modrinth.com/mod/coroutil)
- [Cozy](https://modrinth.com/mod/cozy)
- [Create](https://modrinth.com/mod/create)
- [Create Confectionery](https://www.curseforge.com/projects/531834)
- [Create Crafts & Additions](https://modrinth.com/mod/createaddition)
- [Create Deco](https://modrinth.com/mod/create-deco)
- [Create: Interiors](https://modrinth.com/mod/interiors)
- [CreativeCore](https://modrinth.com/mod/creativecore)
- [Critters and Companions](https://modrinth.com/mod/critters-and-companions)
- [Croptopia](https://www.curseforge.com/projects/415438)
- [Cupboard utilities](https://www.curseforge.com/projects/326652)
- [Curios API](https://modrinth.com/mod/curios)
- [Deeper and Darker](https://modrinth.com/mod/deeperdarker)
- [Default Options](https://modrinth.com/mod/default-options) *(players only)*
- [Default Skill Trees](https://modrinth.com/mod/default-skill-trees)
- [DEUF - Duplicate Entity UUID Fix](https://www.curseforge.com/projects/296646)
- [Diagonal Fences](https://modrinth.com/mod/diagonal-fences)
- [Diagonal Walls](https://modrinth.com/mod/diagonal-walls)
- [Diagonal Windows](https://modrinth.com/mod/diagonal-windows)
- [Double Doors](https://modrinth.com/mod/double-doors)
- [Dungeon Crawl](https://modrinth.com/mod/dungeoncrawl)
- [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns)
- [Dynamic Lights](https://www.curseforge.com/projects/227874) *(players only)*
- [Dynamic Trees](https://modrinth.com/mod/dynamictrees)
- [Ecologics](https://modrinth.com/mod/ecologics)
- [Embeddium](https://modrinth.com/mod/embeddium) *(players only)*
- [Emojiful](https://modrinth.com/mod/emojiful)
- [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions)
- [Entity Culling](https://modrinth.com/mod/entityculling) *(players only)*
- [Epic Power Bracelets](https://modrinth.com/mod/epic-power-bracelets)
- [Equipment Compare](https://modrinth.com/mod/equipment-compare) *(players only)*
- [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) *(players only)*
- [Exclusive Weapons, Armor and Tools](https://modrinth.com/mod/exclusive-weapons-armor-and-tools)
- [Explorer's Compass](https://modrinth.com/mod/explorers-compass)
- [Explorify](https://modrinth.com/mod/explorify)
- [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) *(players only)*
- [FancyMenu](https://modrinth.com/mod/fancymenu) *(players only)*
- [Farmer's (Delight) Croptopia](https://modrinth.com/mod/farmers-croptopia)
- [Farmer's Delight](https://modrinth.com/mod/farmers-delight)
- [Farmers Delight Christmas edition](https://www.curseforge.com/projects/1134366)
- [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) *(players only)*
- [Fast Paintings](https://modrinth.com/mod/fast-paintings)
- [fastasyncworldsave mod](https://www.curseforge.com/projects/951499)
- [FerriteCore](https://modrinth.com/mod/ferrite-core)
- [Festive Delight - Christmas eve](https://modrinth.com/mod/festive-delight)
- [Framework](https://www.curseforge.com/projects/549225)
- [Frosted Friends](https://modrinth.com/mod/frosted-friends)
- [FTB Library](https://www.curseforge.com/projects/404465)
- [FTB Teams](https://www.curseforge.com/projects/404468)
- [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) *(players only)*
- [Geckolib](https://modrinth.com/mod/geckolib)
- [Geophilic](https://modrinth.com/mod/geophilic)
- [GlitchCore](https://www.curseforge.com/projects/955399)
- [Goblin Traders](https://www.curseforge.com/projects/363703)
- [Gpu memory leak fix](https://www.curseforge.com/projects/882495) *(players only)*
- [Handcrafted](https://modrinth.com/mod/handcrafted)
- [Hunter's Return](https://modrinth.com/mod/hunters-return)
- [Iceberg](https://modrinth.com/mod/iceberg)
- [Illager Invasion](https://modrinth.com/mod/illager-invasion)
- [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) *(players only)*
- [Immersive Melodies](https://modrinth.com/mod/immersive-melodies)
- [Immersive UI](https://modrinth.com/mod/immersive-ui) *(players only)*
- [InventoryHUD+](https://modrinth.com/mod/inventoryhudplus) *(players only)*
- [Iron Chests](https://modrinth.com/mod/iron-chests)
- [It Takes a Pillage](https://modrinth.com/mod/it-takes-a-pillage)
- [Item Highlighter](https://modrinth.com/mod/item-highlighter) *(players only)*
- [ItemPhysic](https://modrinth.com/mod/itemphysic)
- [Jade 🔍](https://modrinth.com/mod/jade)
- [JamLib](https://www.curseforge.com/projects/623764)
- [Journeymap](https://www.curseforge.com/projects/32274)
- [Joy of Painting](https://modrinth.com/mod/joy-of-painting)
- [Just Enough Archaeology](https://www.curseforge.com/projects/890755)
- [Just Enough Guns](https://modrinth.com/mod/just-enough-guns)
- [Just Enough Items (JEI)](https://modrinth.com/mod/jei)
- [Just Enough Professions (JEP)](https://www.curseforge.com/projects/417645)
- [Just Enough Resources](https://www.curseforge.com/projects/240630)
- [Just Zoom](https://modrinth.com/mod/just-zoom) *(players only)*
- [Kiwi 🥝](https://modrinth.com/mod/kiwi)
- [KleeSlabs](https://www.curseforge.com/projects/241895)
- [Knight Lib](https://www.curseforge.com/projects/1105855)
- [Kobolds](https://modrinth.com/mod/kobolds)
- [Konkrete](https://modrinth.com/mod/konkrete) *(players only)*
- [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge)
- [Krypton Reforged](https://www.curseforge.com/projects/549394)
- [L_Ender's Cataclysm](https://modrinth.com/mod/l_enders-cataclysm)
- [lapisreserve](https://www.curseforge.com/projects/399679)
- [libIPN](https://modrinth.com/mod/libipn) *(players only)*
- [Limited Chunkloading](https://www.curseforge.com/projects/456640)
- [Lionfish-API](https://modrinth.com/mod/lionfish-api)
- [Loading Backgrounds](https://modrinth.com/mod/loading-backgrounds) *(players only)*
- [Longer Following Time](https://modrinth.com/mod/longer-following-time)
- [Lootintegrations mod](https://www.curseforge.com/projects/580689)
- [lootintegrations_yungs mod](https://www.curseforge.com/projects/1012211)
- [Lootr](https://modrinth.com/mod/lootr)
- [Macaw's Bridges](https://modrinth.com/mod/macaws-bridges)
- [Macaw's Doors](https://modrinth.com/mod/macaws-doors)
- [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls)
- [Macaw's Furniture](https://modrinth.com/mod/macaws-furniture)
- [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays)
- [Macaw's Lights and Lamps](https://modrinth.com/mod/macaws-lights-and-lamps)
- [Macaw's Oh The Biomes You'll Go / We've Gone](https://modrinth.com/mod/macaws-byg-bwg)
- [Macaw's Paintings](https://modrinth.com/mod/macaws-paintings)
- [Macaw's Paths and Pavings](https://modrinth.com/mod/macaws-paths-and-pavings)
- [Macaw's Roofs](https://modrinth.com/mod/macaws-roofs)
- [Macaw's Stairs](https://modrinth.com/mod/macaws-stairs)
- [Macaw's Trapdoors](https://modrinth.com/mod/macaws-trapdoors)
- [Macaw's Windows](https://modrinth.com/mod/macaws-windows)
- [Maiden's MerryMaking](https://www.curseforge.com/projects/430867)
- [ManyIdeas Christmas](https://modrinth.com/mod/manyideas-christmas)
- [ManyIdeas Core](https://modrinth.com/mod/manyideas-core)
- [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn)
- [Medieval Buildings](https://modrinth.com/mod/medieval-buildings)
- [Medieval Buildings [End Edition]](https://modrinth.com/mod/medieval-buildings-end-edition)
- [Medieval Buildings [Nether Edition]](https://modrinth.com/mod/medieval-buildings-nether-edition)
- [Melody](https://modrinth.com/mod/melody) *(players only)*
- [memorysettings mod](https://www.curseforge.com/projects/526901) *(players only)*
- [MES - Moog's End Structures](https://modrinth.com/mod/mes-moogs-end-structures)
- [MmmMmmMmmMmm](https://modrinth.com/mod/mmmmmmmmmmmm)
- [MNS - Moog's Nether Structures](https://modrinth.com/mod/mns-moogs-nether-structures)
- [MOA DECOR: HOLIDAYS](https://www.curseforge.com/projects/920001)
- [Mob Drops Recipes [End]](https://modrinth.com/mod/mob-drops-recipes-end)
- [Mob Drops Recipes [Nether]](https://modrinth.com/mod/mob-drops-recipes-nether)
- [Mob Drops Recipes [Overworld]](https://modrinth.com/mod/mob-drops-recipes-overworld)
- [Mobtimizations - Entity Performance Fixes](https://modrinth.com/mod/mobtimizations)
- [ModernFix](https://modrinth.com/mod/modernfix)
- [MonoLib](https://modrinth.com/mod/monolib)
- [Moog's Structure Lib (moogs_structures)](https://modrinth.com/mod/moogs-structure-lib)
- [Moonlight Lib](https://modrinth.com/mod/moonlight)
- [More Beautiful Torches](https://modrinth.com/mod/more-beautiful-torches)
- [More Bows and Arrows](https://modrinth.com/mod/more-bows-and-arrows)
- [More Useful Copper](https://modrinth.com/mod/more-useful-copper)
- [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) *(players only)*
- [Mowzie's Mobs](https://modrinth.com/mod/mowzies-mobs)
- [MrCrayfish's Furniture Mod: Refurbished](https://www.curseforge.com/projects/897116)
- [Mutant Monsters](https://modrinth.com/mod/mutant-monsters)
- [MVS - Moog's Voyager Structures](https://modrinth.com/mod/moogs-voyager-structures)
- [My Server Is Compatible](https://modrinth.com/mod/my-server-is-compatible) *(players only)*
- [Naturalist](https://modrinth.com/mod/naturalist)
- [Nature's Compass](https://modrinth.com/mod/natures-compass)
- [Necronomicon API](https://modrinth.com/mod/necronomicon)
- [Neruina](https://www.curseforge.com/projects/851046)
- [NetherPortalFix](https://www.curseforge.com/projects/241160)
- [New Slab Variants](https://modrinth.com/mod/new-slab-variants)
- [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) *(players only)*
- [Ocean's Delight](https://modrinth.com/mod/oceans-delight)
- [Oculus](https://modrinth.com/mod/oculus) *(players only)*
- [Oh The Biomes We've Gone](https://modrinth.com/mod/oh-the-biomes-weve-gone)
- [Oh The Trees You'll Grow](https://modrinth.com/mod/oh-the-trees-youll-grow)
- [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims)
- [Patchouli](https://modrinth.com/mod/patchouli)
- [Peaceful Hunger | UPDATED](https://modrinth.com/mod/peaceful-hunger)
- [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier)
- [Ping Wheel](https://modrinth.com/mod/ping-wheel)
- [Placebo](https://modrinth.com/mod/placebo)
- [Platform](https://modrinth.com/mod/platform)
- [Polymorph](https://modrinth.com/mod/polymorph)
- [Primal Winter](https://modrinth.com/mod/primal-winter)
- [Pufferfish's Attributes](https://modrinth.com/mod/attributes)
- [Puzzles Lib](https://modrinth.com/mod/puzzles-lib)
- [Radium](https://modrinth.com/mod/radium)
- [Realm RPG: Fallen Adventurers](https://modrinth.com/mod/realm-rpg-fallen-adventurers)
- [recipeessentials mod](https://www.curseforge.com/projects/907856)
- [Resourceful Lib](https://modrinth.com/mod/resourceful-lib)
- [RightClickHarvest](https://modrinth.com/mod/rightclickharvest)
- [Searchables](https://www.curseforge.com/projects/858542) *(players only)*
- [Serene Seasons](https://www.curseforge.com/projects/291874)
- [ShatterLib | OctoLib](https://modrinth.com/mod/shatterbyte-lib)
- [Simple Villager Follow](https://modrinth.com/mod/simple-villager-follow) *(players only)*
- [Simple Voice Chat](https://www.curseforge.com/projects/416089)
- [Sit](https://modrinth.com/mod/bl4cks-sit)
- [Skiing-forge](https://www.curseforge.com/projects/1260068)
- [Skinned Lanterns](https://www.curseforge.com/projects/414154)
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
- [Sophisticated Backpacks](https://www.curseforge.com/projects/422301)
- [Sophisticated Core](https://www.curseforge.com/projects/618298)
- [Sophisticated Storage](https://www.curseforge.com/projects/619320)
- [Sound Physics Remastered](https://www.curseforge.com/projects/535489) *(players only)*
- [spark](https://modrinth.com/mod/spark)
- [Stackable Stew and Soup](https://modrinth.com/mod/stackable-stew-and-soup)
- [StartInv](https://modrinth.com/mod/startinv)
- [Stronger Snowballs](https://modrinth.com/mod/stronger-snowballs)
- [Structure Essentials mod](https://www.curseforge.com/projects/832882)
- [Structure Gel API](https://modrinth.com/mod/structure-gel-api)
- [SuperMartijn642's Config Lib](https://modrinth.com/mod/supermartijn642s-config-lib)
- [SuperMartijn642's Core Lib](https://modrinth.com/mod/supermartijn642s-core-lib)
- [SuperOreBlock](https://modrinth.com/mod/superoreblock)
- [Supplementaries](https://modrinth.com/mod/supplementaries)
- [Supplementaries Squared](https://modrinth.com/mod/supplementaries-squared)
- [TerraBlender](https://www.curseforge.com/projects/563928)
- [TFM's Best of All Worlds](https://www.curseforge.com/projects/981727)
- [The Afterdark](https://modrinth.com/mod/the-afterdark)
- [The Orcs](https://www.curseforge.com/projects/976768)
- [The Twilight Forest](https://www.curseforge.com/projects/227639)
- [Time On Display](https://modrinth.com/mod/time-on-display) *(players only)*
- [Tiny Skeletons](https://modrinth.com/mod/tiny-skeletons)
- [Tips](https://modrinth.com/mod/tips)
- [Toast Control](https://modrinth.com/mod/toast-control) *(players only)*
- [TorchMaster](https://modrinth.com/mod/torchmaster)
- [Trading Post](https://modrinth.com/mod/trading-post)
- [Traveler's Compass](https://modrinth.com/mod/travelers-compass)
- [TrimsEffects](https://modrinth.com/mod/trimseffects)
- [Tumbleweed](https://www.curseforge.com/projects/245028)
- [UI Library Mod](https://www.curseforge.com/projects/522992)
- [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal)
- [Vanilla Backport](https://modrinth.com/mod/vanillabackport)
- [Visual Workbench](https://modrinth.com/mod/visual-workbench)
- [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) *(players only)*
- [Waystones](https://www.curseforge.com/projects/245755)
- [Wither Skeleton Tweaks](https://modrinth.com/mod/wither-skeleton-tweaks)
- [XP Tome](https://modrinth.com/mod/xp-tome)
- [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster)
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

**Resource packs (6):** [Christmas Background Music 1.20-1.20.6](https://www.curseforge.com/projects/1164309), [Christmas Yeti Totem](https://www.curseforge.com/projects/1186539), [Default-Style Christmas Pack](https://modrinth.com/resourcepack/default-style-christmas-pack), [Immersive Interfaces](https://modrinth.com/resourcepack/shrimps-immersive-interfaces), [Immersive Interfaces - Curios API Mod Support](https://modrinth.com/resourcepack/immersive-interfaces-curios-api-mod-support), [Immersive Interfaces - Farmer's Delight](https://modrinth.com/resourcepack/immersive-interfaces-farmers-delight)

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
