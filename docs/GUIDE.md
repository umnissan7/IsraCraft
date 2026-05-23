# IsraCraft — Complete Self-Management Guide

This guide covers everything you need to run and manage your server **without any external help**.

---

## Your Server at a Glance

| What | Value |
|------|-------|
| **Server IP** | `82.70.217.224` |
| **Minecraft address** | `82.70.217.224` (port 25565, default) |
| **Dynmap web map** | http://82.70.217.224:8123 |
| **Hosted on** | Oracle Cloud — Jerusalem region (free forever) |
| **Software** | Paper MC 1.21.4 |
| **SSH key** | `C:\Users\meirh\.ssh\isracraft_key` |
| **GitHub repo** | https://github.com/umnissan7/IsraCraft |

---

## Documents in This Folder

| File | What it covers |
|------|---------------|
| [server-management.md](server-management.md) | Start, stop, restart, logs, backups |
| [admin-commands.md](admin-commands.md) | How to op players, ban, kick, give items, teleport |
| [plugins-guide.md](plugins-guide.md) | How each plugin works and basic config |
| [troubleshooting.md](troubleshooting.md) | Common problems and how to fix them |
| [free-hosting-guide.md](free-hosting-guide.md) | Oracle Cloud setup reference |
| [map-creation-guide.md](map-creation-guide.md) | How to build the Israel terrain in WorldPainter |

---

## Quick Reference: Most Common Tasks

### Connect to your server (SSH)
Open PowerShell and run:
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224
```

### Check if server is running
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\diagnose.py
```

### Restart the server
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\fix-restart.py
```

### Op a player (make them admin)
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\op-player.py TheirUsername
```

### View live server logs
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker logs isracraft -f --tail 50"
```

### Send a server command (e.g. `/say Hello`)
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli say Hello"
```

---

## How the Server Works (Architecture)

```
Your PC  ──(SSH)──►  Oracle Cloud VM (82.70.217.224)
                           │
                     Docker container "isracraft"
                           │
                     Paper MC 1.21.4
                           │
              ┌────────────┼────────────┐
           Port 25565   Port 8123    Port 25575
           Minecraft    Dynmap map    RCON (admin)
```

- **Docker** keeps the server isolated and restartable
- **Paper MC** is the Minecraft server (faster than vanilla, supports plugins)
- **Volumes** store world data separately from the server software — safe to restart/update
- **RCON** lets you send admin commands remotely (password: `IsraCraft2026!`)

---

## Making Changes to the Server

### Edit server.properties (whitelist, difficulty, max players, etc.)
```powershell
# SSH in, then:
sudo docker exec -it isracraft nano /opt/minecraft/server.properties
# After saving, restart:
sudo docker restart isracraft
```

### Add a plugin
1. Find the plugin `.jar` on https://modrinth.com or https://hangar.papermc.io
2. Copy it to the server:
```powershell
scp -i C:\Users\meirh\.ssh\isracraft_key plugin.jar ubuntu@82.70.217.224:/tmp/
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker cp /tmp/plugin.jar isracraft:/opt/minecraft/plugins/"
```
3. Restart the server

### Update the server (after `git push`)
```powershell
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224
cd IsraCraft
git pull
sudo docker compose up -d --build
```

---

## Costs

| Resource | Cost |
|----------|------|
| Oracle Cloud VM (4 CPU, 24GB RAM) | **$0 forever** (Always Free tier) |
| Oracle Cloud storage (200GB) | **$0 forever** |
| Domain name (nip.io alias) | **$0** |
| GitHub repository | **$0** |
| **Total** | **$0/month** |

> ⚠️ Oracle will send billing emails about your free trial expiring — this is normal. Your **Always Free** resources (the VM) are **never charged** even after the trial ends.
