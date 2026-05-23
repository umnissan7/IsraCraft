# Plugins Guide

All plugins installed on IsraCraft, what they do, and how to configure them.

---

## Installed Plugins

| Plugin | Version | Purpose | Status |
|--------|---------|---------|--------|
| BetonQuest | 3.0.0-DEV-804 | Quest system | ✅ Working |
| WorldEdit | 7.3.19 | Terrain editing | ✅ Working |
| WorldGuard | 7.0.16 | Region protection | ⚠️ API warning (still works) |
| EssentialsX | 2.20.1 | Core utilities | ✅ Working |
| EssentialsXSpawn | 2.20.1 | Spawn control | ✅ Working |
| Dynmap | 3.7-SNAPSHOT | Live web map | ✅ Working |
| Multiverse-Core | 5.7.0-pre | Multi-world | ✅ Working |
| Citizens | 2.0.42 | NPCs | ❌ Incompatible with 1.21.4 |

---

## BetonQuest (Quest System)

**What it does:** Handles all quests, objectives, conversations, and rewards.

**Quest files are in:** `/opt/minecraft/plugins/BetonQuest/`

**Key concepts:**
- **Package** = a folder with quest files (e.g. `quests/jerusalem/`)
- **Conversation** = dialogue tree with an NPC
- **Objective** = task a player must complete (kill, collect, reach location, etc.)
- **Event** = something that happens (give item, teleport, run command)
- **Condition** = check before allowing something (has item, visited place, etc.)

**Adding a quest:**
1. SSH into VM
2. `sudo docker exec -it isracraft bash`
3. `cd /opt/minecraft/plugins/BetonQuest/QuestPackages/`
4. Create a new folder: `mkdir myquest`
5. Create `main.yml`, `conversations/npc.yml`, `events.yml`, `objectives.yml`, `conditions.yml`
6. In-game: `/bq reload`

**Minimal quest example** (`QuestPackages/test/main.yml`):
```yaml
npcs:
  guard: 'Guard'

objectives:
  kill_zombie:
    instruction: 'kill ZOMBIE amount:5'

events:
  give_diamond:
    instruction: 'give diamond:1'

conversations:
  guard:
    quester: Guard
    first: start
    NPC_options:
      start:
        text: 'Kill 5 zombies for me!'
        events: ''
        conditions: ''
        pointer: player_accept
    player_options:
      player_accept:
        text: 'I will do it!'
        events: 'start:kill_zombie'
        pointer: ''
```

**Reload quests without restart:** `/bq reload`

**Check player quest progress:** `/bq journal PlayerName`

**Documentation:** https://docs.betonquest.org/

---

## WorldEdit (Terrain Editing)

**What it does:** Select regions and modify terrain in bulk.

**To use it:** You must be OP. Type `//wand` to get a wooden axe selection tool.

**Basic workflow:**
1. Left-click with axe → sets Position 1
2. Right-click with axe → sets Position 2 (defines a box)
3. `//set stone` → fills the box with stone
4. `//undo` → undo last action

**Useful commands for map building:**
```
//naturalize          Fill selection with natural layers (grass/dirt/stone)
//smooth 3            Smooth terrain in selection (3 iterations)
//overlay grass_block Put grass on top of all exposed surfaces
//flora               Add flowers/plants randomly
//forest oak          Generate oak forest in selection
//snow                Add snow layers
```

**Brush tool** (paint terrain while flying):
```
/br sphere stone 3    Spherical brush, 3 block radius
/br smooth            Smoothing brush
//mask grass_block    Only affect grass blocks
/br none              Remove brush
```

**Documentation:** https://worldedit.enginehub.org/en/latest/

---

## WorldGuard (Region Protection)

**What it does:** Protects areas from being griefed or modified.

**To protect an area:**
1. Select it with WorldEdit (`//wand`)
2. `/rg define jerusalem` — creates a region called "jerusalem"
3. `/rg flag jerusalem build deny` — nobody can build there (except OPs)
4. `/rg addmember jerusalem PlayerName` — allow one specific player

**Important flags:**
```
/rg flag REGION pvp deny                  No PVP
/rg flag REGION mob-spawning deny         No mob spawns
/rg flag REGION entry deny                Nobody can enter
/rg flag REGION greeting "Welcome!"       Message on entry
/rg flag REGION farewell "Goodbye!"       Message on exit
/rg flag REGION fly allow                 Allow flying in region
/rg flag REGION game-mode creative        Force creative mode
/rg flag REGION heal-amount 1             Heal 1HP/sec in region
```

**Documentation:** https://worldguard.enginehub.org/en/latest/

---

## EssentialsX (Core Utilities)

**What it does:** Hundreds of useful commands — teleport, kits, warps, homes, economy, etc.

**Config file:** `/opt/minecraft/plugins/Essentials/config.yml`

**Key config options to know:**
```yaml
# Allow /fly for survival players:
allow-flight: true

# Starting money amount:
starting-balance: 0

# Teleport cooldown (seconds):
teleport-cooldown: 3

# Max homes per player:
sethome-multiple:
  default: 3

# Disable /god for non-ops:
ops-name-color: 'none'
```

**Setting up kits:**
```yaml
# In plugins/Essentials/kits.yml:
kits:
  starter:
    delay: 86400   # 24h cooldown
    items:
      - bread 16
      - wooden_sword 1
      - map 1
```
Players get it with: `/kit starter`

**Documentation:** https://essentialsx.net/wiki/Home.html

---

## Dynmap (Live Web Map)

**What it does:** Creates a real-time web map of your world, accessible in a browser.

**View the map:** http://82.70.217.224:8123

**Config:** `/opt/minecraft/plugins/dynmap/configuration.txt`

**Useful commands:**
```
/dynmap hide           Hide yourself from the map
/dynmap show           Show yourself on the map
/dynmap reload         Reload config without restart
/dynmap fullrender     Force render entire world (slow!)
/dynmap cancelrender   Stop rendering
```

**Add a marker on the map:**
```
/dmarker add "Jerusalem Old City" icon:church
/dmarker addset "Historical Sites" label:"Historical Sites"
```

**Documentation:** https://github.com/webbukkit/dynmap/wiki

---

## Multiverse-Core (Multiple Worlds)

**What it does:** Manages multiple worlds. IsraCraft has: `israel` (main), `israel_nether`, `israel_the_end`.

**Commands:**
```
/mv list                    List all worlds
/mv tp PlayerName WorldName Teleport player to world
/mv create NewWorld normal  Create a new world
/mv import ExistingFolder normal  Import existing world folder
/mv info israel             Info about a world
/mv setspawn                Set spawn for current world
/mv delete WorldName        Delete a world permanently
```

**Documentation:** https://github.com/Multiverse/Multiverse-Core/wiki

---

## Citizens (NPCs) — Currently Incompatible

Citizens 2.0.42 does not support Minecraft 1.21.4. The plugin is installed but disabled.

**To get NPCs working:**
1. Check https://citizens2.net/ for a 1.21.4-compatible release
2. Download the new version
3. Upload to server:
```powershell
scp -i C:\Users\meirh\.ssh\isracraft_key Citizens.jar ubuntu@82.70.217.224:/tmp/
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker cp /tmp/Citizens.jar isracraft:/opt/minecraft/plugins/Citizens.jar && sudo docker restart isracraft"
```

**Alternative:** Use **FancyNPCs** (works on 1.21.4):
- Download: https://modrinth.com/plugin/fancynpcs
- Upload same way as above

---

## Adding New Plugins

1. Find plugin on https://modrinth.com or https://hangar.papermc.io
2. Make sure it supports **Paper 1.21.4**
3. Download the `.jar` file
4. Upload to server:
```powershell
scp -i C:\Users\meirh\.ssh\isracraft_key PluginName.jar ubuntu@82.70.217.224:/tmp/
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker cp /tmp/PluginName.jar isracraft:/opt/minecraft/plugins/ && sudo docker restart isracraft"
```
5. Check it loaded: `sudo docker logs isracraft 2>&1 | grep PluginName`

## Removing Plugins

```bash
sudo docker exec isracraft rm /opt/minecraft/plugins/PluginName.jar
sudo docker restart isracraft
```

## Plugin Config Files Location

All plugin configs are inside the container at:
```
/opt/minecraft/plugins/PluginName/
```

To edit a config:
```bash
sudo docker exec -it isracraft nano /opt/minecraft/plugins/EssentialsX/config.yml
sudo docker exec isracraft rcon-cli reload confirm   # or restart
```
