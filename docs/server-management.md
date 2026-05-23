# Server Management Guide

Everything about starting, stopping, monitoring, and backing up your IsraCraft server.

---

## Daily Operations

### Check server status
```powershell
# From your PC:
python C:\Users\meirh\Git\IsraCraft\scripts\diagnose.py
```
Output tells you: container status, open ports, Docker volumes.

### View live logs
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker logs isracraft -f --tail 100"
```
Press `Ctrl+C` to stop watching.

### Check who is online
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli list"
```

---

## Start / Stop / Restart

### Stop the server (gracefully)
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker stop isracraft"
```

### Start the server
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker start isracraft"
```

### Restart the server
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\fix-restart.py
```
> This script also fixes session.lock errors that happen after crashes.

### Full rebuild (if you updated Dockerfile or docker-compose.yml)
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224
cd IsraCraft
sudo docker compose down
sudo docker compose up -d --build
```

---

## Sending Console Commands

You can run any Minecraft server command without being in-game:

```powershell
# Template:
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli COMMAND"

# Examples:
sudo docker exec isracraft rcon-cli list                   # who's online
sudo docker exec isracraft rcon-cli say Server restarting  # broadcast message
sudo docker exec isracraft rcon-cli op Notch               # make Notch admin
sudo docker exec isracraft rcon-cli ban SomeGriefer        # ban player
sudo docker exec isracraft rcon-cli difficulty hard        # change difficulty
sudo docker exec isracraft rcon-cli time set day           # set time to day
sudo docker exec isracraft rcon-cli weather clear          # clear weather
sudo docker exec isracraft rcon-cli save-all               # force world save
```

> **Note:** `rcon-cli` works because RCON is enabled (password: `IsraCraft2026!`, port 25575).
> If `rcon-cli` is not found, use: `sudo docker exec -i isracraft bash -c 'echo "COMMAND" > /proc/1/fd/0'`

---

## RCON Password

RCON lets you send commands to the server remotely.

| Setting | Value |
|---------|-------|
| Host | `82.70.217.224` |
| Port | `25575` |
| Password | `IsraCraft2026!` |

To change the password:
1. SSH into the VM
2. `sudo docker exec isracraft nano /opt/minecraft/server.properties`
3. Change `rcon.password=IsraCraft2026!` to your new password
4. `sudo docker restart isracraft`

---

## Backups

### Manual backup of world data
```powershell
# SSH into VM first, then:
sudo docker exec isracraft bash -c "cd /opt/minecraft && tar czf /tmp/backup-$(date +%Y%m%d).tar.gz israel israel_nether israel_the_end"
sudo docker cp isracraft:/tmp/backup-$(date +%Y%m%d).tar.gz ~/
```

### Download backup to your PC
```powershell
scp -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224:~/backup-*.tar.gz C:\Users\meirh\Git\IsraCraft\backups\
```

### Restore from backup
```powershell
# Upload backup:
scp -i C:\Users\meirh\.ssh\isracraft_key C:\Users\meirh\Git\IsraCraft\backups\backup-20260524.tar.gz ubuntu@82.70.217.224:~/
# Restore (SSH into VM):
sudo docker stop isracraft
sudo docker cp ~/backup-20260524.tar.gz isracraft:/tmp/
sudo docker exec isracraft bash -c "cd /opt/minecraft && tar xzf /tmp/backup-20260524.tar.gz"
sudo docker start isracraft
```

### Set up automatic daily backups
SSH into the VM and run:
```bash
crontab -e
# Add this line (runs backup every day at 3am):
0 3 * * * sudo docker exec isracraft bash -c "cd /opt/minecraft && tar czf /home/ubuntu/backup-\$(date +\%Y\%m\%d).tar.gz israel israel_nether israel_the_end" && ls /home/ubuntu/backup-*.tar.gz | head -n -7 | xargs rm -f
```
This keeps the last 7 daily backups automatically.

---

## Server Properties Reference

Key settings in `/opt/minecraft/server.properties`:

| Property | Default | What it does |
|----------|---------|-------------|
| `max-players` | 50 | Max concurrent players |
| `difficulty` | normal | peaceful / easy / normal / hard |
| `gamemode` | adventure | survival / creative / adventure / spectator |
| `pvp` | true | Allow player vs player combat |
| `online-mode` | true | Require real Minecraft accounts (set false for cracked) |
| `whitelist` | false | Only allow whitelisted players |
| `spawn-protection` | 0 | Radius around spawn that non-ops can't break |
| `motd` | IsraCraft... | Message shown in server list |
| `level-name` | israel | World folder name |

To edit:
```bash
sudo docker exec -it isracraft nano /opt/minecraft/server.properties
# Then restart:
sudo docker restart isracraft
```

---

## Whitelist

Enable whitelist (only approved players can join):
```bash
# Enable:
sudo docker exec isracraft rcon-cli whitelist on
# Add player:
sudo docker exec isracraft rcon-cli whitelist add PlayerName
# Remove player:
sudo docker exec isracraft rcon-cli whitelist remove PlayerName
# View list:
sudo docker exec isracraft rcon-cli whitelist list
```

---

## Resource Usage

Your Oracle Free VM has 4 CPUs and 24GB RAM — very generous for Minecraft.

Check current usage:
```bash
# SSH in, then:
sudo docker stats isracraft --no-stream
htop
df -h   # disk space
```

Minecraft typically uses:
- ~2-3GB RAM with plugins loaded
- ~1 CPU core normally, spikes during chunk generation
- ~5-10GB disk for world data

---

## Updating Paper MC

1. Check latest build: https://papermc.io/downloads/paper
2. Update the Dockerfile:
```dockerfile
# Change the build number in:
RUN curl -o paper.jar "https://api.papermc.io/v2/projects/paper/versions/1.21.4/builds/BUILD/downloads/paper-1.21.4-BUILD.jar"
```
3. Push and rebuild:
```powershell
git add Dockerfile
git commit -m "Update Paper MC to build XXX"
git push
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "cd IsraCraft && git pull && sudo docker compose up -d --build"
```
