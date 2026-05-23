import subprocess, time

key = r'C:\Users\meirh\.ssh\isracraft_key'
ip = '82.70.217.224'

def ssh(cmd):
    r = subprocess.run(['ssh', '-i', key, '-o', 'StrictHostKeyChecking=no', f'ubuntu@{ip}', cmd],
        capture_output=True, text=True, timeout=90)
    return (r.stdout + r.stderr).strip()

print("Stopping container...")
print(ssh('sudo docker stop isracraft'))

print("\nFixing volume ownership (minecraft user = UID 1000)...")
for vol in ['isracraft_minecraft-data', 'isracraft_minecraft-nether', 'isracraft_minecraft-end']:
    result = ssh(f'sudo chown -R 1000:1000 /var/lib/docker/volumes/{vol}/_data 2>&1 && echo "Fixed {vol}" || echo "Vol not found: {vol}"')
    print(result)

print("\nStarting server...")
print(ssh('sudo docker start isracraft'))
print("Waiting 65s for full boot...")
time.sleep(65)

logs = ssh('sudo docker logs isracraft --tail 10 2>&1')
print(logs)
status = ssh('sudo docker inspect isracraft --format={{.State.Status}}')
print(f"\nStatus: {status}")

if 'Done' in logs:
    print("\n=== SERVER IS UP! ===")
    print(ssh("mcrcon -H 127.0.0.1 -P 25575 -p IsraCraft2026! list 2>&1 || echo 'RCON not yet active'"))

print("--- end ---")

# Find and delete session locks from Docker volumes
print("Finding and deleting session.lock files...")
for vol in ['isracraft_minecraft-data', 'isracraft_minecraft-nether', 'isracraft_minecraft-end']:
    vpath = ssh(f'sudo docker volume inspect {vol} --format "{{{{.Mountpoint}}}}" 2>/dev/null || echo ""')
    if vpath:
        result = ssh(f'sudo find {vpath} -name "session.lock" -delete -print 2>/dev/null || echo "none"')
        print(f'  {vol}: {result or "clean"}')

print("Starting server...")
print(ssh('sudo docker start isracraft'))
time.sleep(4)
# Edit server.properties while container is starting (before world loads)
print("Enabling RCON...")
ssh("sudo docker exec isracraft sed -i 's/enable-rcon=false/enable-rcon=true/' /opt/minecraft/server.properties 2>/dev/null || true")
ssh("sudo docker exec isracraft sed -i 's/rcon.password=/rcon.password=IsraCraft2026!/' /opt/minecraft/server.properties 2>/dev/null || true")

print("Waiting 65s for full boot...")
time.sleep(65)

logs = ssh('sudo docker logs isracraft --tail 10 2>&1')
print(logs)
status = ssh('sudo docker inspect isracraft --format={{.State.Status}}')
print(f"\nStatus: {status}")

if 'Done' in logs:
    print("\n=== SERVER IS UP! ===")
    print("Testing RCON...")
    print(ssh("mcrcon -H 127.0.0.1 -P 25575 -p IsraCraft2026! list 2>&1"))
else:
    print("\nStill booting or error - check logs above")


print("Clearing session locks via volume mount...")
clear_cmd = 'sudo docker run --rm -v isracraft_minecraft-data:/data ubuntu:22.04 find /data -name session.lock -delete'
print(ssh(clear_cmd))
clear_cmd2 = 'sudo docker run --rm -v isracraft_minecraft-nether:/data ubuntu:22.04 find /data -name session.lock -delete'
print(ssh(clear_cmd2))

print("Enabling RCON in config...")
rcon_cmd = r"sudo docker run --rm -v isracraft_minecraft-data:/data ubuntu:22.04 bash -c 'sed -i s/enable-rcon=false/enable-rcon=true/ /data/../server.properties 2>/dev/null; echo done'"
# Simpler: update via temp container on compose volume
props_cmd = (
    "sudo docker run --rm "
    "-v $(cd /home/ubuntu/IsraCraft && docker compose config --format=json 2>/dev/null | python3 -c "
    "'import json,sys; c=json.load(sys.stdin); print(list(c[\"volumes\"].keys())[0])' 2>/dev/null || echo isracraft_minecraft-data):/mc "
    "ubuntu:22.04 bash -c "
    "'ls /mc'"
)
# Just mount and edit server.properties from the bind mount path
print(ssh("sudo find /var/lib/docker/volumes -name server.properties 2>/dev/null | head -3"))

print("Starting server...")
print(ssh('sudo docker start isracraft'))
print("Waiting 60s for server to boot fully...")
time.sleep(60)

logs = ssh('sudo docker logs isracraft --tail 15 2>&1')
print(logs)

status = ssh('sudo docker inspect isracraft --format={{.State.Status}}')
print(f"\nContainer status: {status}")

if 'Done' in logs:
    print("\nServer is UP and running!")
    # Now enable RCON while running
    print(ssh("sudo docker exec isracraft sed -i 's/enable-rcon=false/enable-rcon=true/' /opt/minecraft/server.properties"))
    print(ssh("sudo docker exec isracraft sed -i 's/rcon.password=/rcon.password=IsraCraft2026!/' /opt/minecraft/server.properties"))
    print("RCON will be active after next restart")
else:
    print("\nServer still loading or has issues - check logs above")
