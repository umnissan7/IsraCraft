"""Find Dynmap and WorldEdit compatible with 1.21.11."""
import urllib.request
import json
import urllib.parse

def api_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "isracraft/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read())
    except Exception as e:
        return {"error": str(e)}

def modrinth_versions(slug, gv="1.21.11", loaders=None):
    params = {"game_versions": json.dumps([gv])}
    if loaders:
        params["loaders"] = json.dumps(loaders)
    url = f"https://api.modrinth.com/v2/project/{slug}/version?{urllib.parse.urlencode(params)}"
    r = api_get(url)
    if isinstance(r, list) and r:
        return r
    # fallback without version filter
    r = api_get(f"https://api.modrinth.com/v2/project/{slug}/version")
    return r if isinstance(r, list) else []

# Dynmap
print("=== Dynmap ===")
for v in modrinth_versions("dynmap", loaders=["spigot","paper","bukkit"])[:3]:
    for f in v["files"]:
        if f.get("primary"):
            print(f"  {v['version_number']}: {f['filename']} -> {f['url']}")

# WorldEdit
print("=== WorldEdit ===")
r = api_get("https://api.github.com/repos/EngineHub/WorldEdit/releases/latest")
if "tag_name" in r:
    print(f"  GitHub: {r['tag_name']}")
    for asset in r.get("assets", []):
        if "bukkit" in asset["name"]:
            print(f"  {asset['name']}: {asset['browser_download_url']}")

for v in modrinth_versions("worldedit", loaders=["bukkit","spigot","paper"])[:2]:
    for f in v["files"]:
        if f.get("primary"):
            print(f"  {v['version_number']}: {f['filename']} -> {f['url']}")
