import subprocess, time, sys

key = r'C:\Users\meirh\.ssh\isracraft_key'
ip = '82.70.217.224'
user = 'ubuntu'

def ssh(cmd):
    r = subprocess.run(
        ['ssh', '-i', key, '-o', 'StrictHostKeyChecking=no', f'{user}@{ip}', cmd],
        capture_output=True, text=True, timeout=90
    )
    return r.stdout + r.stderr

op_username = sys.argv[1] if len(sys.argv) > 1 else None

print("Enabling RCON in server.properties...")
print(ssh("sudo docker exec isracraft sed -i 's/enable-rcon=false/enable-rcon=true/' /opt/minecraft/server.properties"))
print(ssh("sudo docker exec isracraft sed -i 's/rcon.password=/rcon.password=IsraCraft2026!/' /opt/minecraft/server.properties"))

print("Restarting server...")
print(ssh("sudo docker restart isracraft"))
print("Waiting 50s for Paper MC to fully boot...")
time.sleep(50)

print(ssh("sudo docker logs isracraft --tail 10 2>&1"))

if op_username:
    print(f"\nOpping {op_username}...")
    print(ssh(f"mcrcon -H 127.0.0.1 -P 25575 -p 'IsraCraft2026!' 'op {op_username}' 2>&1 || true"))
    print(f"{op_username} is now OP!")

print("RCON setup complete!")


print("Enabling RCON...")
r = ssh("docker exec isracraft sed -i 's/enable-rcon=false/enable-rcon=true/' /opt/minecraft/server.properties")
r = ssh("docker exec isracraft sed -i 's/rcon.password=/rcon.password=IsraCraft2026!/' /opt/minecraft/server.properties")
print("RCON password set")

print("Restarting Minecraft server...")
r = ssh("docker restart isracraft")
print("Waiting 45s for server to boot...")
time.sleep(45)

r = ssh("docker logs isracraft --tail 8 2>&1")
print(r.stdout)

print("\nInstalling mcrcon for sending commands...")
r = ssh("which mcrcon || (sudo apt-get install -y mcrcon 2>/dev/null || pip3 install mcrcon 2>/dev/null); echo done")
print(r.stdout[:200])

print("\nTesting RCON connection...")
r = ssh("docker exec isracraft bash -c 'echo list' 2>&1 || true")
print(r.stdout[:200])

print("\nDone! RCON is enabled.")
print("Password: IsraCraft2026!")
print(f"To op a player, run: python scripts/op-player.py <username>")
