# IsraCraft - Minecraft Java Server

A free Minecraft Java Edition server featuring a detailed Israel-shaped map with historically-themed quests. Hosted 24/7 on Oracle Cloud (free forever).

## 🟢 Server is LIVE

| | |
|---|---|
| **Connect in Minecraft** | `82.70.217.224` |
| **Live web map** | http://82.70.217.224:8123 |
| **Version** | Paper MC 1.21.4 |
| **Hosted** | Oracle Cloud — Jerusalem region |

---

## 📚 Documentation

| Guide | Description |
|-------|-------------|
| [docs/GUIDE.md](docs/GUIDE.md) | **Start here** — full overview and quick reference |
| [docs/server-management.md](docs/server-management.md) | Start/stop/restart, logs, backups, updates |
| [docs/admin-commands.md](docs/admin-commands.md) | All admin commands, in-game and remote |
| [docs/plugins-guide.md](docs/plugins-guide.md) | Every plugin explained with setup tips |
| [docs/troubleshooting.md](docs/troubleshooting.md) | Fix common problems |
| [docs/free-hosting-guide.md](docs/free-hosting-guide.md) | Oracle Cloud setup reference |
| [docs/map-creation-guide.md](docs/map-creation-guide.md) | Build the Israel terrain in WorldPainter |

---

## 🔧 Scripts

| Script | Usage |
|--------|-------|
| `scripts/op-player.py` | `python scripts/op-player.py Username` — make a player admin |
| `scripts/fix-restart.py` | Fix session.lock errors and restart server |
| `scripts/diagnose.py` | Check server status |
| `scripts/create-oracle-vm.py` | (One-time) Create Oracle Cloud VM |
| `deploy.sh` | Full server deployment on a fresh Linux VM |

---

## Architecture

```
IsraCraft/
├── server/              # Paper MC server files
├── plugins/             # Server plugins
├── map/                 # World files (Israel terrain)
├── quests/              # Quest configurations
├── scripts/             # Setup & maintenance scripts
└── docs/                # Documentation
```

## Requirements (All Free)

- Java 21 (OpenJDK)
- Paper MC 1.21.x (free, high-performance Spigot fork)
- WorldPainter (free map editor for custom terrain)
- Plugins (all free):
  - BetonQuest or QuestCreator (quest system)
  - WorldGuard + WorldEdit (region protection & building)
  - EssentialsX (core server utilities)
  - Multiverse-Core (world management)
  - Citizens (NPCs for quest givers)
  - Dynmap (live web map)

## Setup Steps

### 1. Install Java 21
Download from https://adoptium.net/

### 2. Download Paper MC Server
Get latest from https://papermc.io/downloads

### 3. Create the Israel Map (WorldPainter)
- Download WorldPainter from https://www.worldpainter.net/
- Import real Israel heightmap data (free from terrain.party or tangrams)
- Scale: ~1:100 (Israel is ~470km long → ~4700 blocks)
- Add biomes matching real geography:
  - Negev Desert → Desert/Badlands biome
  - Galilee → Forest/Plains biome
  - Dead Sea → Deep ocean (lowest point)
  - Mediterranean coast → Beach biome
  - Golan Heights → Mountains biome
  - Jordan Valley → Savanna biome

### 4. Quest System (BetonQuest)
Free plugin with scripted quests, NPCs, dialogue trees, and objectives.

## Quick Start

```powershell
# Run the setup script
.\scripts\setup.ps1
```
