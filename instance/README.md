# Whiteout 3.1.0: every file, to set up by hand

This folder is a complete Minecraft game folder for Whiteout: 147 mods, 3 resource
packs, 4 shader packs, and the pack's configs. Every file is the official one from CurseForge or
Modrinth ([MODS.md](../MODS.md) has each file's SHA-1 and official page).

## Set it up

1. Make a **Minecraft 1.20.1** profile with **Forge 47.4.10**:
   - CurseForge App: My Modpacks → Create Custom Profile → 1.20.1, Forge 47.4.10.
   - Prism / MultiMC: new instance 1.20.1, then Edit → Version → Install Forge 47.4.10.
   - Normal launcher: run the Forge 1.20.1-47.4.10 installer from https://files.minecraftforge.net, then pick the
     Forge profile.
2. Get this folder: on GitHub, **Code** → **Download ZIP**, unzip it, and open `instance`.
3. **Download the 2 files below** (too big for GitHub) from their official pages into the folder named in
   the first column. Pick exactly the file named there; the SHA-1 lets you check it.
4. Copy everything in this folder (`mods`, `resourcepacks`, `shaderpacks`, `config`, `defaultconfigs`, `fancymenu_data`,
   `immersive_library`, `journeymap`, `servers.dat`, `options.txt`) into the profile's game folder (CurseForge: the
   profile's ... menu → Open Folder; normal launcher: `.minecraft`). Remove any other mods from `mods` first.
   `options.txt` holds the pack's default settings; leave it out to keep your own keybinds and video settings.
5. Give Minecraft at least 6 GB of memory (8 is better).
6. Optional check: `python3 verify.py <the game folder>` (in the repo's top folder) confirms every file is the official
   one and nothing is missing or extra.
7. Multiplayer → Whiteout (`vivo-lds.tun.ply.gg`, already in the list). Not whitelisted yet? `/whitelist add <name>` in
   the 2DLarp SMP Discord.

## Download these yourself

| Put in | Name | Official page | File | SHA-1 |
|---|---|---|---|---|
| `resourcepacks/` | Christmas Background Music 1.20-1.20.6 | [CurseForge](https://www.curseforge.com/projects/1164309) | `Christmas Background Music 1.20-1.20.6.zip` | `b6182086b1097e390fe5419b4a933aa75e094fcb` |
| `mods/` | L_Ender's Cataclysm | [CurseForge](https://www.curseforge.com/projects/551586) · [Modrinth](https://modrinth.com/mod/l_enders-cataclysm) | `L_Enders_Cataclysm-3.16.jar` | `25d84c486a817ba54362ea1f4b82b6d3802cc074` |
