import urllib.request, json, urllib.parse

def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "isracraft/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())

def modrinth_latest(slug, gv="26.1.2", loaders=None):
    params = {"game_versions": json.dumps([gv])}
    if loaders:
        params["loaders"] = json.dumps(loaders)
    url = f"https://api.modrinth.com/v2/project/{slug}/version?{urllib.parse.urlencode(params)}"
    try:
        versions = api(url)
    except:
        versions = []
    if not versions:
        # Try without gv filter
        try:
            versions = api(f"https://api.modrinth.com/v2/project/{slug}/version")
        except:
            versions = []
    if versions:
        for f in versions[0]["files"]:
            if f.get("primary"):
                return versions[0]["version_number"], f["url"], f["filename"], versions[0].get("game_versions", [])
        return versions[0]["version_number"], versions[0]["files"][0]["url"], versions[0]["files"][0]["filename"], versions[0].get("game_versions", [])
    return None, None, None, []

plugins = [
    ("bluemap", "swbUV1cr"),
    ("worldedit", "1u6JkXh5"),
    ("essentialsx", "essentialsx"),
    ("betonquest", "betonquest"),
    ("multiverse-core", "3wmN97b8"),
]

for name, slug in plugins:
    ver, url, fname, gvs = modrinth_latest(slug, loaders=["paper", "spigot", "purpur", "bukkit"])
    print(f"{name}: v{ver} - {fname}")
    if gvs:
        print(f"  game_versions: {gvs[-3:]}")
    print(f"  url: {url}")
    print()

