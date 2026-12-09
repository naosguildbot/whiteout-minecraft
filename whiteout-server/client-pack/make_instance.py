"""Builds a ready-to-copy game folder with every file of the Whiteout pack, for people who set it up by hand.

Usage: python3 make_instance.py SERVER_DIR PACK_OUT_DIR DEST_DIR

PACK_OUT_DIR is where package.sh / build_christmas_pack.py wrote mods.json and "Whiteout <version>.zip". DEST_DIR is
emptied and filled with mods/, resourcepacks/, shaderpacks/, the pack's configs and a README.md. Files over 95 MB
(GitHub's limit is 100 MB) are left out and listed in the README with their official download links and SHA-1.
"""
import hashlib, json, pathlib, shutil, sys, zipfile

server, pack_out, dest = (pathlib.Path(a) for a in sys.argv[1:4])
data = json.loads((pack_out / "mods.json").read_text())
version = data["version"]
roots = [server / "client-pack" / "christmas" / "files", server / "mods"]
LIMIT = 95_000_000
SKIP_ROOT = ("overrides/638988357530671726.png", "overrides/cf-modpack.ico")  # the original pack's icon

if dest.exists():
    shutil.rmtree(dest)
dest.mkdir(parents=True)
too_big = []
for m in data["mods"]:
    src = next(r / m["file"] for r in roots if (r / m["file"]).exists())
    if hashlib.sha1(src.read_bytes()).hexdigest() != m["sha1"]:
        sys.exit(f"{src} does not match its SHA-1 in mods.json")
    if src.stat().st_size > LIMIT:
        too_big.append(m)
        continue
    (dest / m["folder"]).mkdir(exist_ok=True)
    shutil.copy2(src, dest / m["folder"] / m["file"])
with zipfile.ZipFile(pack_out / f"Whiteout {version}.zip") as z:
    for i in z.infolist():
        if i.is_dir() or not i.filename.startswith("overrides/") or i.filename in SKIP_ROOT:
            continue
        target = dest / i.filename[len("overrides/"):]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(z.read(i))

counts = {f: sum(1 for m in data["mods"] if m["folder"] == f) for f in ("mods", "resourcepacks", "shaderpacks")}
big = "\n".join(f"| `{m['folder']}/` | {m['title']} | [CurseForge]({m['curseforge']})"
                + (f" · [Modrinth]({m['modrinth']})" if m["modrinth"] else "")
                + f" | `{m['file']}` | `{m['sha1']}` |" for m in too_big)
(dest / "README.md").write_text(f"""# Whiteout {version}: every file, to set up by hand

This folder is a complete Minecraft game folder for Whiteout: {counts['mods']} mods, {counts['resourcepacks']} resource
packs, {counts['shaderpacks']} shader packs, and the pack's configs. Every file is the official one from CurseForge or
Modrinth ([MODS.md](../MODS.md) has each file's SHA-1 and official page).

## Set it up

1. Make a **Minecraft 1.20.1** profile with **Forge 47.4.10**:
   - CurseForge App: My Modpacks → Create Custom Profile → 1.20.1, Forge 47.4.10.
   - Prism / MultiMC: new instance 1.20.1, then Edit → Version → Install Forge 47.4.10.
   - Normal launcher: run the Forge 1.20.1-47.4.10 installer from https://files.minecraftforge.net, then pick the
     Forge profile.
2. Get this folder: on GitHub, **Code** → **Download ZIP**, unzip it, and open `instance`.
3. **Download the {len(too_big)} files below** (too big for GitHub) from their official pages into the folder named in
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
{big}
""")
print(f"{dest}: {sum(counts.values()) - len(too_big)} files copied, {len(too_big)} too big for GitHub: "
      f"{[m['file'] for m in too_big]}")
