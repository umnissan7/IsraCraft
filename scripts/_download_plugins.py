"""Fetch fresh plugin JARs from Modrinth and download them."""
import urllib.request
import json
import os

PLUGINS_DIR = "/opt/minecraft/plugins"

PLUGINS = [
    ("fRQREgAc", "Dynmap.jar",          ["spigot", "paper"]),
    ("bGOIcoHk", "EssentialsX.jar",     ["spigot", "paper"]),
    ("bGOIcoHk", "EssentialsXSpawn-addon.jar", ["spigot", "paper"]),
    ("1u6JkXh5", "WorldEdit.jar",       ["spigot", "paper", "bukkit"]),
    ("VFNTqoOS", "BetonQuest.jar",       ["spigot", "paper"]),
    ("3wmN97b8", "Multiverse-Core.jar", ["spigot", "paper"]),
]

def get_download_url(project_id, loaders):
    import urllib.parse
    loaders_json = json.dumps(loaders)
    gv_json = json.dumps(["1.21.4"])
    url = (f"https://api.modrinth.com/v2/project/{project_id}/version"
           f"?game_versions={urllib.parse.quote(gv_json)}"
           f"&loaders={urllib.parse.quote(loaders_json)}")
    req = urllib.request.Request(url, headers={"User-Agent": "isracraft-setup/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        versions = json.loads(r.read())
    if not versions:
        return None, None
    # Find primary file
    for f in versions[0]["files"]:
        if f.get("primary"):
            return f["url"], f["filename"]
    return versions[0]["files"][0]["url"], versions[0]["files"][0]["filename"]

for project_id, dest_name, loaders in PLUGINS:
    print(f"Fetching URL for {dest_name} ...")
    try:
        url, fname = get_download_url(project_id, loaders)
        if not url:
            print(f"  No compatible version found for {dest_name}")
            continue
        print(f"  -> {fname}")
        dest = os.path.join(PLUGINS_DIR, dest_name)
        urllib.request.urlretrieve(url, dest)
        size = os.path.getsize(dest)
        print(f"  Downloaded {size:,} bytes to {dest}")
    except Exception as e:
        print(f"  ERROR: {e}")

print("\nDone! Plugin JARs:")
for f in os.listdir(PLUGINS_DIR):
    if f.endswith(".jar"):
        size = os.path.getsize(os.path.join(PLUGINS_DIR, f))
        print(f"  {f}: {size:,} bytes")
