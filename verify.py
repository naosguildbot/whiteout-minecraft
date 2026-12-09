"""Checks a Whiteout install against the official file list.

Usage: python3 verify.py INSTANCE_FOLDER [mods.json]

INSTANCE_FOLDER is the folder that has mods/ in it (CurseForge: right-click the profile -> Open Folder; Modrinth App:
the instance's ... menu -> Open folder). Every jar, resource pack and shader pack is hashed and compared with
mods.json, which lists the SHA-1 of the official CurseForge/Modrinth file for each one.
"""
import hashlib, json, pathlib, sys

inst = pathlib.Path(sys.argv[1]).expanduser()
listing = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(__file__).with_name("mods.json")
data = json.loads(listing.read_text())
by_sha = {m["sha1"]: m for m in data["mods"]}
ok, unknown, seen = [], [], set()
for folder in ("mods", "resourcepacks", "shaderpacks"):
    d = inst / folder
    if not d.is_dir():
        continue
    for f in sorted(d.iterdir()):
        if not f.is_file() or f.suffix not in (".jar", ".zip"):
            continue
        sha = hashlib.sha1(f.read_bytes()).hexdigest()
        m = by_sha.get(sha)
        if m:
            ok.append(f.name)
            seen.add(sha)
        else:
            unknown.append(f"{folder}/{f.name}  (SHA-1 {sha})")
missing = [f"{m['folder']}/{m['file']}" for m in data["mods"] if m["sha1"] not in seen]
print(f"Whiteout {data['version']}: {len(ok)} files match the official ones.")
if unknown:
    print(f"\n{len(unknown)} files are NOT in the pack (added by you, or changed):")
    print("\n".join("  " + u for u in unknown))
if missing:
    print(f"\n{len(missing)} files from the pack are missing:")
    print("\n".join("  " + m for m in missing))
if not unknown and not missing:
    print("Everything matches.")
