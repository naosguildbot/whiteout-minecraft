"""Builds the Whiteout client .mrpack from the server's mods plus client-only jars.
Usage: python3 build_mrpack.py SERVER_DIR CLIENT_ONLY_DIR OUT.mrpack [VERSION] [MODS.json]
MODS.json (optional) gets the mod list with names and Modrinth links, for the Discord bot's /modpack."""
import hashlib, json, pathlib, re, struct, sys, urllib.request, zipfile

server, client_only, out = map(pathlib.Path, sys.argv[1:4])
version_id = sys.argv[4] if len(sys.argv) > 4 else "1.0.0"
mods_json = pathlib.Path(sys.argv[5]) if len(sys.argv) > 5 else None
# Mods only the server needs (players' games don't): left out of the pack
SERVER_ONLY = ("Chunky-", "Terralith", "tectonic-", "lithostitched-")
UA = {"User-Agent": "modpack-builder/1.0", "Content-Type": "application/json"}

all_server = sorted((server / "mods").glob("*.jar"))
jars = [(p, "required") for p in all_server if not p.name.startswith(SERVER_ONLY)]
jars += [(p, "unsupported") for p in sorted(client_only.glob("*.jar"))]
server_only = [p for p in all_server if p.name.startswith(SERVER_ONLY)]
info = {}
for p, server_env in jars + [(p, "server-only") for p in server_only]:
    data = p.read_bytes()
    info[p] = dict(sha1=hashlib.sha1(data).hexdigest(), sha512=hashlib.sha512(data).hexdigest(), size=len(data), server=server_env)


def api(path, body=None):
    req = urllib.request.Request("https://api.modrinth.com/v2" + path, headers=UA,
                                 data=json.dumps(body).encode() if body is not None else None)
    return json.load(urllib.request.urlopen(req, timeout=30))


found = api("/version_files", {"hashes": [i["sha1"] for i in info.values()], "algorithm": "sha1"})

files, missing = [], []
for p, server_env in jars:
    i = info[p]
    version = found.get(i["sha1"])
    url = next((f["url"] for f in version["files"] if f["hashes"]["sha1"] == i["sha1"]), None) if version else None
    if not url:
        missing.append(p)
        continue
    files.append({"path": f"mods/{p.name}", "hashes": {"sha1": i["sha1"], "sha512": i["sha512"]},
                  "env": {"client": "required", "server": i["server"]}, "downloads": [url], "fileSize": i["size"]})


def nbt_string(s):
    b = s.encode()
    return struct.pack(">H", len(b)) + b


def servers_dat(name, ip):
    entry = b"\x08" + nbt_string("name") + nbt_string(name) + b"\x08" + nbt_string("ip") + nbt_string(ip) + b"\x00"
    return b"\x0a" + nbt_string("") + b"\x09" + nbt_string("servers") + b"\x0a" + struct.pack(">i", 1) + entry + b"\x00"


index = {"formatVersion": 1, "game": "minecraft", "versionId": version_id, "name": "Whiteout",
         "summary": "Co-op survival in an endless blizzard full of wildlife, with proximity voice chat.",
         "files": files, "dependencies": {"minecraft": "1.20.1", "forge": "47.4.10"}}
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("modrinth.index.json", json.dumps(index, indent=1))
    z.writestr("overrides/servers.dat", servers_dat("Whiteout", "vivo-lds.tun.ply.gg"))
    for p in missing:  # not on Modrinth: ship the jar itself
        z.write(p, f"overrides/mods/{p.name}")
    cfg = server / "config"
    z.write(cfg / "primalwinter.toml", "overrides/config/primalwinter.toml")  # its fog/snow settings are client side
    if any(p.name.startswith("legendarysurvivaloverhaul") for p, _ in jars):  # only while that mod is in the pack
        z.write(cfg / "legendarysurvivaloverhaul/legendarysurvivaloverhaul-common.toml",
                "overrides/config/legendarysurvivaloverhaul/legendarysurvivaloverhaul-common.toml")
        for j in sorted((cfg / "legendarysurvivaloverhaul" / "json").rglob("*")):
            if j.is_file():
                z.write(j, "overrides/config/" + str(j.relative_to(cfg)))

if mods_json:
    project_ids = sorted({v["project_id"] for v in found.values()})
    projects = {p["id"]: p for p in api("/projects?ids=" + urllib.request.quote(json.dumps(project_ids)))}
    entries = []
    for p, i in info.items():
        side = {"required": "both", "unsupported": "client", "server-only": "server"}[i["server"]]
        v = found.get(i["sha1"])
        proj = projects.get(v["project_id"]) if v else None
        if proj:
            entries.append({"title": proj["title"], "version": v["version_number"], "side": side,
                            "url": f"https://modrinth.com/{proj['project_type']}/{proj['slug']}"})
        else:  # not on Modrinth: take the name and version from the jar
            try:
                toml = zipfile.ZipFile(p).read("META-INF/mods.toml").decode()
                title = re.search(r'displayName\s*=\s*"([^"]+)"', toml).group(1)
                version = re.search(r'^\s*version\s*=\s*"([^"$]+)"', toml, re.M).group(1)
            except (KeyError, AttributeError, zipfile.BadZipFile):
                title, version = p.stem, ""
            entries.append({"title": title, "version": version, "side": side, "url": None})
    entries.sort(key=lambda e: e["title"].lower())
    mods_json.write_text(json.dumps({"version": version_id, "mods": entries}, indent=1))

print(f"{len(files)} mods from Modrinth, {len(missing)} bundled: {[p.name for p in missing]}")
print(out, out.stat().st_size, "bytes")
