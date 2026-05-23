# IsraCraft - Minecraft Java Server

A free Minecraft Java Edition server featuring a detailed Israel-shaped map with quests.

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
