import urllib.request, json, urllib.parse

def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "isracraft/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())

# EssentialsX GitHub releases
print("=== EssentialsX GitHub releases ===")
try:
    releases = api("https://api.github.com/repos/EssentialsX/Essentials/releases")
    for rel in releases[:5]:
        print(f"  {rel['tag_name']} ({rel['published_at'][:10]}): prerelease={rel['prerelease']}")
except Exception as e:
    print(f"  Error: {e}")

# EssentialsX Modrinth
print("\n=== EssentialsX Modrinth ===")
try:
    versions = api("https://api.modrinth.com/v2/project/essentialsx/version")
    for v in versions[:5]:
        gvs = v.get("game_versions", [])
        print(f"  {v['version_number']}: game_versions={gvs[-5:]}")
        for f in v["files"]:
            if f.get("primary"):
                print(f"    {f['filename']}: {f['url']}")
except Exception as e:
    print(f"  Error: {e}")

# BetonQuest Modrinth - all versions
print("\n=== BetonQuest Modrinth ===")
try:
    versions = api("https://api.modrinth.com/v2/project/betonquest/version")
    for v in versions[:5]:
        gvs = v.get("game_versions", [])
        print(f"  {v['version_number']}: game_versions={gvs[-5:]}")
        for f in v["files"]:
            if f.get("primary"):
                print(f"    {f['filename']}: {f['url']}")
except Exception as e:
    print(f"  Error: {e}")
