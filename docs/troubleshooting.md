# Troubleshooting Guide

Solutions to every common problem with your IsraCraft server.

---

## Problem: Can't Connect to Server

### Check if it's running
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\diagnose.py
```
If status shows `restarting` or `exited`, the server crashed — see "Server keeps crashing" below.

### Check ports are open
```powershell
python -c "import socket; s=socket.create_connection(('82.70.217.224',25565),timeout=5); print('OPEN'); s.close()"
```
If this fails, either the server is down or Oracle's firewall closed. Check Oracle Console → Networking → Security Lists.

### Make sure you're using the right address
- In Minecraft: **Multiplayer → Add Server**
- Server Address: `82.70.217.224` (just the IP, no port needed)
- Or: `82.70.217.224.nip.io`

### `online-mode` issue
If players get "Not authenticated with Minecraft.net" — they need a **paid Minecraft Java account**.
To allow cracked accounts (not recommended for security):
```bash
sudo docker exec isracraft bash -c "sed -i 's/online-mode=true/online-mode=false/' /opt/minecraft/server.properties"
sudo docker restart isracraft
```

---

## Problem: Server Crashed / Won't Start

### Fix session.lock error
This happens after an unclean shutdown:
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\fix-restart.py
```

### Check what caused the crash
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker logs isracraft --tail 50 2>&1"
```
Look for `ERROR` or `Exception` lines near the bottom.

### Server ran out of memory
If you see `OutOfMemoryError` in logs:
```bash
# SSH into VM, edit docker-compose.yml to increase memory:
cd IsraCraft
nano docker-compose.yml
# Change: -Xmx3G to -Xmx6G
sudo docker compose up -d --build
```

### Server won't start after update
```bash
sudo docker compose down
sudo docker compose up -d --build 2>&1 | tail -30
```

---

## Problem: Plugin Not Working

### Check if plugin loaded
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker logs isracraft 2>&1 | grep -i 'error\|failed\|disabl' | head -20"
```

### Check plugin list
In-game: `/plugins` — green = working, red = failed.

### Common plugin errors

| Error | Cause | Fix |
|-------|-------|-----|
| `Unsupported API version` | Plugin built for wrong MC version | Download newer version of plugin |
| `ClassNotFoundException` | Missing dependency plugin | Install the required dependency first |
| `Not compatible with your version` | Too old/new MC | Get correct plugin version from Modrinth |
| `Could not load plugin` | Corrupt .jar file | Re-download the plugin |

### Re-download a plugin
```bash
# SSH in, then:
cd /opt/minecraft/plugins
sudo rm PluginName.jar
sudo wget -O PluginName.jar "DOWNLOAD_URL"
sudo docker restart isracraft
```

---

## Problem: World is Corrupt / Missing

### Check if world files exist
```bash
sudo docker exec isracraft ls -la /opt/minecraft/israel/
```
You should see: `level.dat`, `region/`, `session.lock`, etc.

### Restore from backup
```powershell
# Copy your backup to the VM:
scp -i C:\Users\meirh\.ssh\isracraft_key C:\Users\meirh\Git\IsraCraft\backups\backup-20260524.tar.gz ubuntu@82.70.217.224:~/
# SSH in and restore:
sudo docker stop isracraft
sudo docker exec isracraft bash -c "cd /opt/minecraft && rm -rf israel israel_nether israel_the_end && tar xzf /tmp/backup-20260524.tar.gz"
sudo docker start isracraft
```

---

## Problem: Very High Lag / TPS Drop

TPS (Ticks Per Second) should be 20. Below 18 = lag.

### Check TPS in-game
Type: `/tps`

### Find what's causing lag
```bash
# Run spark profiler (built into Paper):
sudo docker exec isracraft rcon-cli spark profiler start
# Wait 30 seconds, then:
sudo docker exec isracraft rcon-cli spark profiler stop
# It gives you a link to view the profiler results
```

### Quick fixes for lag
```bash
# Reduce view distance (default 10, try 6):
sudo docker exec isracraft bash -c "sed -i 's/view-distance=10/view-distance=6/' /opt/minecraft/server.properties"
# Reduce simulation distance:
sudo docker exec isracraft bash -c "sed -i 's/simulation-distance=8/simulation-distance=4/' /opt/minecraft/server.properties"
sudo docker restart isracraft
```

---

## Problem: SSH Won't Connect

### Test connectivity
```powershell
Test-NetConnection -ComputerName 82.70.217.224 -Port 22
```

### VM might be stopped
1. Go to https://cloud.oracle.com
2. Sign in → Compute → Instances
3. Check if `isracraft` instance is Running
4. If stopped, click **Start**

### Key file permissions issue (Windows)
```powershell
icacls C:\Users\meirh\.ssh\isracraft_key /inheritance:r /grant:r "meirh:R"
```

---

## Problem: Oracle Cloud — Out of Free Resources

If you accidentally created paid resources:
1. Go to Oracle Cloud Console → **Billing → Cost Analysis**
2. Check what's costing money
3. Delete anything that isn't:
   - VM.Standard.A1.Flex (1-4 OCPUs, 1-24GB — always free)
   - Boot volume up to 200GB — always free
   - VCN + subnet — always free

---

## Problem: Firewall Blocking Players

### Re-open ports in Oracle Console
1. https://cloud.oracle.com → Sign in
2. **Networking → Virtual Cloud Networks → isracraft-vcn**
3. **Security Lists → Default Security List → Add Ingress Rules**
4. Add: Source `0.0.0.0/0`, TCP, Port `25565`
5. Add: Source `0.0.0.0/0`, TCP, Port `8123`

### Also open in the VM's OS firewall
```bash
sudo iptables -I INPUT -p tcp --dport 25565 -j ACCEPT
sudo iptables -I INPUT -p tcp --dport 8123 -j ACCEPT
sudo netfilter-persistent save
```

---

## Problem: Docker Container Keeps Restarting

Check exit code:
```bash
sudo docker inspect isracraft --format='{{.State.ExitCode}}'
```

| Exit Code | Meaning |
|-----------|---------|
| 0 | Clean shutdown |
| 1 | Java error (check logs) |
| 137 | Killed by OS (out of memory) |
| 143 | SIGTERM (normal stop) |

For exit code 137 (OOM), increase Java heap:
```bash
cd IsraCraft
# Edit docker-compose.yml: change -Xmx3G to -Xmx8G
sudo docker compose up -d --build
```

---

## Useful Log Patterns

```bash
# All errors:
sudo docker logs isracraft 2>&1 | grep -i error

# Plugin loading issues:
sudo docker logs isracraft 2>&1 | grep -i "disabl\|failed\|could not"

# Crash reason:
sudo docker logs isracraft 2>&1 | grep -A5 "Exception\|crash"

# Player connections:
sudo docker logs isracraft 2>&1 | grep -i "logged in\|left the game"

# Server start time:
sudo docker logs isracraft 2>&1 | grep "Done"
```

---

## Reset Everything (Nuclear Option)

If you need a completely fresh start:
```bash
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224
sudo docker compose down
sudo docker volume rm isracraft_minecraft-data isracraft_minecraft-nether isracraft_minecraft-end
cd IsraCraft
git pull
sudo docker compose up -d --build
```
> ⚠️ This **deletes all world data**. Make a backup first!
