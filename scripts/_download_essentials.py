"""Fetch EssentialsX and BetonQuest from Modrinth without version filter."""
import urllib.request
import json
import os

PLUGINS_DIR = "/tmp/mc_plugins"

def fetch_versions(project_id, loaders=None, gv=None):
    import urllib.parse
    url = f"https://api.modrinth.com/v2/project/{project_id}/version"
    params = {}
    if gv:
        params["game_versions"] = json.dumps(gv)
    if loaders:
        params["loaders"] = json.dumps(loaders)
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "isracraft/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read())
    except Exception as e:
        print(f"    fetch error: {e}")
        return []

def download_plugin(project_id, dest_name, loaders_list, try_gv=["1.21.4"]):
    print(f"Fetching {dest_name} ...")
    versions = fetch_versions(project_id, loaders_list, gv=try_gv)
    if not versions:
        print("  Retrying without game_version filter...")
        versions = fetch_versions(project_id, loaders_list)
    if not versions:
        print("  Retrying without any filter...")
        versions = fetch_versions(project_id)
    if not versions:
        print(f"  ERROR: no versions found")
        return
    # Pick primary file
    for f in versions[0]["files"]:
        if f.get("primary"):
            url, fname = f["url"], f["filename"]
            break
    else:
        url, fname = versions[0]["files"][0]["url"], versions[0]["files"][0]["filename"]
    print(f"  -> {fname}")
    dest = os.path.join(PLUGINS_DIR, dest_name)
    urllib.request.urlretrieve(url, dest)
    size = os.path.getsize(dest)
    print(f"  Downloaded {size:,} bytes")

# EssentialsX main jar
download_plugin("bGOIcoHk", "EssentialsX.jar", ["paper", "spigot", "bukkit"])

# EssentialsXSpawn - separate modrinth project or addon file
# Try the same project but look for the Spawn jar
print("Looking for EssentialsXSpawn...")
versions = fetch_versions("bGOIcoHk")
if versions:
    for f in versions[0]["files"]:
        print(f"  file: {f['filename']}")
        if "Spawn" in f["filename"]:
            dest = os.path.join(PLUGINS_DIR, "EssentialsXSpawn.jar")
            urllib.request.urlretrieve(f["url"], dest)
            print(f"  Downloaded EssentialsXSpawn: {os.path.getsize(dest):,} bytes")

# BetonQuest
download_plugin("VFNTqoOS", "BetonQuest.jar", ["paper", "spigot"])

print("\nAll plugin JARs:")
for f in sorted(os.listdir(PLUGINS_DIR)):
    if f.endswith(".jar"):
        size = os.path.getsize(os.path.join(PLUGINS_DIR, f))
        print(f"  {f}: {size:,} bytes")
