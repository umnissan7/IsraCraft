import urllib.request, json

def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "isracraft/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read())
    except Exception as e:
        return {"error": str(e)}

# Check EssentialsX CI
print("=== EssentialsX CI (ci.ender.zone) ===")
d = api("https://ci.ender.zone/job/EssentialsX/lastSuccessfulBuild/api/json")
if "error" not in d:
    print(f"  Build: {d.get('displayName', '?')}")
    for a in d.get("artifacts", []):
        print(f"  {a['relativePath']}")
else:
    print(f"  {d['error']}")

# Check EssentialsX dev on modrinth channels
print("\n=== Try EssentialsX-dev Modrinth search ===")
d = api("https://api.modrinth.com/v2/search?query=essentialsx&facets=[[%22game_versions:26.1.2%22]]")
if "error" not in d:
    for hit in d.get("hits", [])[:5]:
        print(f"  {hit['slug']}: {hit['title']}")
else:
    print(f"  {d['error']}")

# Try hangar for EssentialsX  
print("\n=== Hangar (PaperMC plugin platform) ===")
d = api("https://hangar.papermc.io/api/v1/projects?q=essentials&limit=5")
if "error" not in d:
    for proj in d.get("result", []):
        print(f"  {proj['name']} ({proj['namespace']['owner']}): {proj.get('lastUpdated', '?')[:10]}")
else:
    print(f"  {d['error']}")
