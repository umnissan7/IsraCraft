import subprocess, sys, json, urllib.request

key = r'C:\Users\meirh\.ssh\isracraft_key'
ip = '82.70.217.224'

def ssh(cmd):
    r = subprocess.run(['ssh', '-i', key, '-o', 'StrictHostKeyChecking=no', f'ubuntu@{ip}', cmd],
        capture_output=True, text=True, timeout=30)
    return (r.stdout + r.stderr).strip()

if len(sys.argv) < 2:
    print("Usage: python op-player.py <minecraft_username>")
    sys.exit(1)

username = sys.argv[1]

print(f"Looking up UUID for '{username}' from Mojang...")
try:
    with urllib.request.urlopen(f'https://api.mojang.com/users/profiles/minecraft/{username}', timeout=10) as resp:
        data = json.loads(resp.read())
    uid = data['id']
    uuid = f'{uid[0:8]}-{uid[8:12]}-{uid[12:16]}-{uid[16:20]}-{uid[20:]}'
    print(f"UUID: {uuid}")
except Exception as e:
    print(f"Could not find player '{username}': {e}")
    sys.exit(1)

ops_json = json.dumps([{"uuid": uuid, "name": username, "level": 4, "bypassesPlayerLimit": True}])

print("Writing to ops.json on server...")
result = ssh(f"echo '{ops_json}' | sudo docker exec -i isracraft tee /opt/minecraft/ops.json")
print(result or "Written")
print(f"\n{username} is now OP (level 4 admin) on IsraCraft!")
print("ops.json takes effect immediately - no restart needed.")
