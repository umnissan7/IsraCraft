# IsraCraft - Status Report (May 24, 2026)

## Project Vision

**IsraCraft** is an immersive, historically-accurate Minecraft recreation of Israel — a quest-driven educational experience where players explore 10+ geographic regions, interact with 32+ NPCs, and complete 40+ quests teaching Israel's geography, history, and culture.

---

## WHAT YOU WANT vs WHAT EXISTS

| Component | Goal | Current State | Status |
|-----------|------|---------------|--------|
| **Server Version** | Latest MC (26.1.2) | Purpur 26.1.2 on Java 25 | ✅ Done |
| **Hosting** | 24/7 Oracle Cloud Free | Running at 82.70.217.224 | ✅ Done |
| **Web Map** | Live browser map | BlueMap 5.20 on port 8123 | ✅ Done |
| **Game Mode** | Adventure | Adventure mode set | ✅ Done |
| **Max Players** | 50 | 50 | ✅ Done |
| **Admin OP** | mosheChayim | OP granted | ✅ Done |
| **Israel Map Terrain** | Detailed heightmap (1:200 scale), biomes, landmarks | **4 flat chunks only (3.4MB)** - empty flat world | 🔴 Not Built |
| **Cities & Buildings** | Tel Aviv, Jerusalem, Haifa, Eilat, Jaffa, Acre, etc. | Nothing built | 🔴 Not Built |
| **Quest System** | 40+ quests with dialogue, objectives, rewards | BetonQuest removed (crashes on 26.1.2) | 🔴 Not Working |
| **NPCs** | 32+ historical characters across all regions | Citizens plugin not installed (needs FancyNPCs or similar) | 🔴 Not Working |
| **WorldGuard** | Region protection for key areas | Not installed | 🔴 Missing |
| **Citizens Plugin** | NPC spawning & interactions | Not installed (was incompatible) | 🔴 Missing |
| **BetonQuest** | Quest engine | Removed (crashes on Purpur 26.1.2) | 🔴 Missing |
| **EssentialsX** | Core utilities | v2.22.0-dev working | ✅ Done |
| **WorldEdit** | Building tools | v7.4.3 working | ✅ Done |
| **Multiverse** | Multi-world management | v5.7.0-pre.1 working | ✅ Done |
| **BlueMap** | Web-based 3D map | v5.20 working on :8123 | ✅ Done |
| **RCON** | Remote admin commands | Enabled, password set | ✅ Done |
| **Spawn Point** | Ben Gurion Airport area (100, 65, 100) | Default spawn (not configured to specific coords) | 🟡 Partial |
| **Historical Narratives** | Dialogue scripts for all NPCs | Written in quest-templates.yml but not deployed | 🟡 Designed Only |
| **Region Protections** | PvP-off in cities, build protection | No regions defined | 🔴 Not Set |

---

## PLUGINS: NEEDED vs INSTALLED

| Plugin | Needed For | Installed? | Working? |
|--------|-----------|-----------|----------|
| **Purpur 26.1.2** | Server core | ✅ Yes | ✅ Yes |
| **BlueMap** | Web map | ✅ Yes | ✅ Yes |
| **EssentialsX** | Commands, warps, kits | ✅ Yes (2.22-dev) | ✅ Yes |
| **EssentialsXSpawn** | Spawn management | ✅ Yes | ✅ Yes |
| **WorldEdit** | Map building | ✅ Yes | ✅ Yes |
| **Multiverse-Core** | World management | ✅ Yes | ✅ Yes |
| **BetonQuest** | Quest system (40+ quests) | ❌ No (removed - crashes) | ❌ Blocked |
| **Citizens / FancyNPCs** | 32+ historical NPCs | ❌ No | ❌ Missing |
| **WorldGuard** | Region protection | ❌ No | ❌ Missing |

---

## MAP STATUS

**Designed (in docs):**
- Mediterranean Coast (beaches, Tel Aviv, Jaffa, Haifa)
- Negev Desert (Makhtesh Ramon crater, Eilat)
- Judean Desert (Dead Sea at y=30, Qumran caves)
- Galilee (Sea of Galilee, Rosh HaNikra, forests)
- Golan Heights (Mount Hermon y=140+, Gamla)
- Jerusalem (Old City 4 quarters, Western Wall tunnels)
- Jordan Valley (agricultural plains)
- Judean Hills (rocky ancient terrain)

**Actually exists:**
- 4 region files covering ~1024x1024 blocks of **flat grass** (superflat world)
- No terrain, no buildings, no landmarks, no biome differentiation

---

## QUEST STATUS

**Designed (40+ quests in quest-templates.yml):**
- Prologue: Arrival at Ben Gurion Airport
- Judean Desert: Dead Sea Scrolls, Mar Saba Monastery, Dead Sea
- Negev: Water pipeline, Nabatean city, Kibbutz farming
- Tel Aviv/Jaffa: Trade routes, Bauhaus architecture, ancient port
- Jerusalem: Old City quarters, Western Wall tunnels, Shuk marketplace
- Makhtesh Ramon: Bandits, geology, spice route
- Galilee: Bar Kokhba caves, Rosh HaNikra, fishing, catacombs
- Masada: Zealot treasure, Roman siege, sunrise climb
- Golan Heights: Gamla, war bunkers, Mount Hermon
- Eilat: Coral reef diving, Solomon's Mines
- Haifa: Bahai Gardens, Mount Carmel
- Acre: Crusader tunnels
- Final Journey: Capstone quest

**Actually deployed:** Zero. No quest packages exist on the server.

---

## WHAT'S WORKING RIGHT NOW

1. ✅ Server online at `82.70.217.224:25565` (Minecraft 26.1.2)
2. ✅ BlueMap at `http://82.70.217.224:8123`
3. ✅ mosheChayim is OP
4. ✅ EssentialsX (warps, tp, kits, homes)
5. ✅ WorldEdit (ready for building)
6. ✅ Multiverse (3 worlds loaded)
7. ✅ RCON enabled for remote management

---

## CRITICAL BLOCKERS

| # | Blocker | Impact | Fix |
|---|---------|--------|-----|
| 1 | **No terrain** | Players see only flat grass. No Israel. | Import heightmap via WorldPainter or build manually with WorldEdit |
| 2 | **No BetonQuest** | Zero quests available | Wait for compatible version or switch to alternative (Quests plugin, NotQuests) |
| 3 | **No NPC plugin** | Zero NPCs can exist | Install FancyNPCs or ZNPCsPlus (both support 26.1.2) |
| 4 | **No WorldGuard** | No grief/PvP protection for built areas | Install WorldGuard 7.x for 26.1.2 |

---

## SUMMARY

**Infrastructure: 100% ready.** Server, hosting, ports, admin access, map viewer — all working.

**Content: ~0% built.** The world is empty flat grass. No map terrain, no buildings, no NPCs, no quests are deployed. All 40+ quests exist only as design documents in the Git repo.

**Next step:** Build the Israel terrain map (WorldPainter heightmap import is the fastest path), then install NPC + quest plugins and deploy the pre-designed content.
