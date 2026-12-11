"""Builds the Whiteout 3.x client packs: The Christmas Chronicles (CurseForge) without its quests, plus Whiteout's
own client mods (Primal Winter, Open Parties and Claims) and settings.

Usage: python3 build_christmas_pack.py SERVER_DIR OUTDIR VERSION

Reads client-pack/christmas/ (the original pack.zip, files/ with every file it lists plus files/index.json,
classify.json) and writes into OUTDIR:
  Whiteout VERSION.zip     CurseForge App: Create Custom Profile -> Import
  Whiteout VERSION.mrpack  Modrinth App: + -> Import
  mods.json                every file with its side, hashes and official pages (the Discord bot and MODS.md use it)
  MODS.md                  the same as a table, for checking the pack
"""
import hashlib, json, pathlib, re, struct, sys, urllib.request, zipfile

server, out, version = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
CH = server / "client-pack" / "christmas"
out.mkdir(parents=True, exist_ok=True)
files_dir = CH / "files"
index = {(e["projectID"], e["fileID"]): e for e in json.load(open(files_dir / "index.json"))}
classify = {e["file"]: e for e in json.load(open(CH / "classify.json"))}
manifest = json.load(open(CH / "meta" / "manifest.json"))

# What changes from the original pack
QUESTS = ("ftb-quests-", "ftb-xmod-compat-", "item-filters-")  # the quest book and the mods only it uses
DEAD = {1319142}  # Immersive Interfaces - Sophisticated (a resource pack): its file was taken down from CurseForge
REPLACE = {1001614: 7923140}  # Lionfish API: the pack's file was taken down; 2.7 (Cataclysm needs 2.4 or newer)
ADD = [  # Whiteout's own mods that players need too (Terralith, Tectonic, Lithostitched and Chunky are server only)
    {"projectID": 393321, "fileID": 4575861, "jar": server / "mods" / "primalwinter-forge-1.20-5.0.0.jar"},
    {"projectID": 636608, "fileID": 7112737, "jar": server / "mods" / "open-parties-and-claims-forge-1.20.1-0.25.8.jar"},
]
# Original overrides left out: the quest book, the pack author's own JourneyMap map (227 MB), a 391 MB music resource
# pack, and unpacked copies of shaders the pack already downloads
SKIP_OVERRIDES = ("overrides/config/ftbquests/", "overrides/defaultconfigs/ftbquests/",
                  "overrides/defaultconfigs/ftbxmodcompat/", "overrides/journeymap/data/", "overrides/resourcepacks/",
                  "overrides/shaderpacks/")

server_jars = {p.name for p in (server / "mods").glob("*.jar")}
entries = []
for f in manifest["files"]:
    pid, fid = f["projectID"], REPLACE.get(f["projectID"], f["fileID"])
    if pid in DEAD:
        continue
    e = index.get((pid, f["fileID"])) if pid not in REPLACE else None
    name = e["filename"] if e else {1001614: "lionfishapi-2.7.jar"}[pid]
    if name.startswith(QUESTS):
        continue
    entries.append({"projectID": pid, "fileID": fid, "path": files_dir / name})
for a in ADD:
    entries.append({"projectID": a["projectID"], "fileID": a["fileID"], "path": a["jar"]})
# keep.txt (3.1.0+): only these files stay in the pack
keep_file = CH / "keep.txt"
if keep_file.exists():
    keep = {l.strip() for l in keep_file.read_text().splitlines() if l.strip() and not l.startswith("#")}
    entries = [e for e in entries if e["path"].name in keep]
    kept_names = {e["path"].name for e in entries}
    if keep - kept_names:
        sys.exit(f"keep.txt names files the pack doesn't have: {sorted(keep - kept_names)}")
    # Settings folders of mods that are gone
    gone = {"overrides/journeymap/": "journeymap-", "overrides/fancymenu_data/": "fancymenu_",
            "overrides/immersive_library/": "minecraft-comes-alive", "overrides/defaultconfigs/": "ftb-library-"}
    SKIP_OVERRIDES += tuple(pre for pre, jar in gone.items() if not any(n.startswith(jar) for n in kept_names))


def api(path, body=None):
    req = urllib.request.Request("https://api.modrinth.com/v2" + path, data=json.dumps(body).encode() if body else None,
                                 headers={"User-Agent": "modpack-builder/1.0", "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))


for e in entries:
    data = e["path"].read_bytes()
    e.update(sha1=hashlib.sha1(data).hexdigest(), sha512=hashlib.sha512(data).hexdigest(), size=len(data))
    n = e["path"].name
    if n.endswith(".jar"):
        e["folder"] = "mods"
        e["side"] = "both" if n in server_jars else "client"
    else:  # a shader pack has shaders/ at the top and no pack.mcmeta (resource packs can have assets/.../shaders/)
        names = zipfile.ZipFile(e["path"]).namelist()
        shader = any(x.startswith("shaders/") for x in names) and "pack.mcmeta" not in names
        e["folder"] = "shaderpacks" if shader else "resourcepacks"
        e["side"] = "client"
found = api("/version_files", {"hashes": [e["sha1"] for e in entries], "algorithm": "sha1"})
pids = sorted({v["project_id"] for v in found.values()})
projects = {}
for i in range(0, len(pids), 100):
    for p in api("/projects?ids=" + urllib.request.quote(json.dumps(pids[i:i + 100]))):
        projects[p["id"]] = p
for e in entries:
    v = found.get(e["sha1"])
    if v:
        e["modrinth_file"] = next(x["url"] for x in v["files"] if x["hashes"]["sha1"] == e["sha1"])
        p = projects[v["project_id"]]
        e["modrinth"] = f"https://modrinth.com/{p['project_type']}/{p['slug']}"
        e["title"] = p["title"]
    if "title" not in e:
        try:
            toml = zipfile.ZipFile(e["path"]).read("META-INF/mods.toml").decode("utf-8", "replace")
            e["title"] = re.search(r'displayName\s*=\s*"([^"]+)"', toml).group(1)
        except (KeyError, AttributeError):
            e["title"] = e["path"].stem
    cf = index.get((e["projectID"], e["fileID"]), {}).get("url")
    e["curseforge_file"] = cf or f"https://www.curseforge.com/api/v1/mods/{e['projectID']}/files/{e['fileID']}/download"
    e["curseforge"] = f"https://www.curseforge.com/projects/{e['projectID']}"
entries.sort(key=lambda e: e["title"].lower())


def nbt_string(s):
    b = s.encode()
    return struct.pack(">H", len(b)) + b


def servers_dat(name, ip):
    entry = b"\x08" + nbt_string("name") + nbt_string(name) + b"\x08" + nbt_string("ip") + nbt_string(ip) + b"\x00"
    return b"\x0a" + nbt_string("") + b"\x09" + nbt_string("servers") + b"\x0a" + struct.pack(">i", 1) + entry + b"\x00"


src = zipfile.ZipFile(CH / "pack.zip")
overrides = [i for i in src.infolist() if i.filename.startswith("overrides/") and not i.is_dir()
             and not i.filename.startswith(SKIP_OVERRIDES)]


# Lighter shader fog (3.1.1). Complementary's "Special Cold/Dry Weather" turns snowfall in cold biomes into a whiteout,
# and Primal Winter keeps every biome snowy and snowing, so players saw ~50 blocks. The fog distance at its maximum
# roughly triples that and keeps the storm look. Iris/Oculus keeps a shader's settings in shaderpacks/<pack name>.txt;
# Euphoria Patcher 1.7.8 makes the "+ EuphoriaPatches_1.7.8" packs at the first start.
SHADERS = ("ComplementaryReimagined_r5.6.1 + EuphoriaPatches_1.7.8", "ComplementaryUnbound_r5.6.1 + EuphoriaPatches_1.7.8")
SHADER_SETTINGS = "ATM_FOG_DISTANCE=300\n"


def write_overrides(z):
    for i in overrides:
        data = src.read(i)
        if i.filename == "overrides/config/oculus.properties":  # the pack points at Euphoria 1.7.4; we ship 1.7.8
            data = data.replace(b"EuphoriaPatches_1.7.4", b"EuphoriaPatches_1.7.8")
        z.writestr(i.filename, data)
    for pack in SHADERS:
        z.writestr(f"overrides/shaderpacks/{pack}.txt", SHADER_SETTINGS)
    z.write(server / "config" / "primalwinter.toml", "overrides/config/primalwinter.toml")
    z.writestr("overrides/servers.dat", servers_dat("Whiteout", "vivo-lds.tun.ply.gg"))


summary = "The environmental side of The Christmas Chronicles in an endless blizzard. Co-op, proximity voice."
cf_manifest = {"minecraft": {"version": "1.20.1", "modLoaders": [{"id": "forge-47.4.10", "primary": True}]},
               "manifestType": "minecraftModpack", "manifestVersion": 1, "name": "Whiteout", "version": version,
               "author": "2DLarp SMP", "overrides": "overrides",
               "files": [{"projectID": e["projectID"], "fileID": e["fileID"], "required": True} for e in entries]}
cf_zip = out / f"Whiteout {version}.zip"
with zipfile.ZipFile(cf_zip, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("manifest.json", json.dumps(cf_manifest, indent=1))
    write_overrides(z)

mr_index = {"formatVersion": 1, "game": "minecraft", "versionId": version, "name": "Whiteout", "summary": summary,
            "dependencies": {"minecraft": "1.20.1", "forge": "47.4.10"},
            "files": [{"path": f"{e['folder']}/{e['path'].name}", "hashes": {"sha1": e["sha1"], "sha512": e["sha512"]},
                       "env": {"client": "required", "server": "required" if e["side"] == "both" else "unsupported"},
                       "downloads": [e.get("modrinth_file") or e["curseforge_file"]], "fileSize": e["size"]}
                      for e in entries]}
mrpack = out / f"Whiteout {version}.mrpack"
with zipfile.ZipFile(mrpack, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("modrinth.index.json", json.dumps(mr_index, indent=1))
    write_overrides(z)

mods = [{"title": e["title"], "file": e["path"].name, "folder": e["folder"], "side": e["side"], "sha1": e["sha1"],
         "sha512": e["sha512"], "size": e["size"], "curseforge": e["curseforge"], "curseforge_project": e["projectID"],
         "curseforge_file_id": e["fileID"], "modrinth": e.get("modrinth"),
         "url": e.get("modrinth") or e["curseforge"]} for e in entries]
server_only = sorted(server_jars - {e["path"].name for e in entries})
(out / "mods.json").write_text(json.dumps({"version": version, "mods": mods, "server_only": server_only}, indent=1))

lines = [f"# Whiteout {version}: every file in the pack", "",
         f"{len(mods)} files: the environmental mods of The Christmas Chronicles 1.4 from CurseForge (no quests), plus "
         "Primal Winter and Open Parties and Claims. Each one is the official file: check the SHA-1 "
         "against the CurseForge or Modrinth page, or run `python3 verify.py <your instance folder>`.", "",
         "| Name | File | Side | SHA-1 | Official page |", "|---|---|---|---|---|"]
for m in mods:
    links = f"[CurseForge]({m['curseforge']})" + (f" · [Modrinth]({m['modrinth']})" if m["modrinth"] else "")
    side = {"both": "everyone", "client": "players only"}[m["side"]]
    lines.append(f"| {m['title'].replace('|', '/')} | `{m['file']}` | {side} | `{m['sha1']}` | {links} |")
lines += ["", "Server only (players don't need these): " + ", ".join(f"`{s}`" for s in server_only), ""]
(out / "MODS.md").write_text("\n".join(lines))

txt = [f"Whiteout {version}: {len(mods)} files (Minecraft 1.20.1, Forge 47.4.10)", ""]
for label, folder in (("Mods", "mods"), ("Resource packs", "resourcepacks"), ("Shader packs", "shaderpacks")):
    items = [m for m in mods if m["folder"] == folder]
    txt.append(f"{label} ({len(items)}):")
    txt += [f"  {m['title']}  -  {m['file']}" + ("  (players only)" if m["side"] == "client" and folder == "mods" else "")
            for m in items]
    txt.append("")
txt.append("Server only (players don't need these): " + ", ".join(server_only))
(out / "MODLIST.txt").write_text("\n".join(txt) + "\n")
print(f"{len(entries)} files ({sum(1 for e in entries if 'modrinth_file' in e)} downloaded from Modrinth in the .mrpack)")
print(cf_zip, cf_zip.stat().st_size)
print(mrpack, mrpack.stat().st_size)
