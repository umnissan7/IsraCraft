Below is a detailed todo list to turn **IsraCraft** from “server infrastructure is ready” into a playable MVP. The biggest gap is that the server works, but the actual game content is still missing: terrain, cities, NPCs, quests, and protections are not deployed yet .

# IsraCraft Detailed TODO List

## Phase 0 — Confirm Technical Baseline

### 0.1 Verify Minecraft/Purpur version

* [ ] Confirm the exact Minecraft version running on the server.
* [ ] Check whether “26.1.2” is the real server version or a typo/mislabel.
* [ ] Run `/version` in-game or via console.
* [ ] Document:

  * Minecraft version
  * Purpur build
  * Java version
  * Plugin API version
* [ ] Decide whether to stay on the current version or downgrade to a more plugin-compatible version.

**Priority:** Critical
**Reason:** BetonQuest and Citizens compatibility depends heavily on server version.

---

### 0.2 Create a full backup before changes

* [ ] Stop the server.
* [ ] Backup the entire server folder.
* [ ] Backup:

  * `/world`
  * `/plugins`
  * `server.properties`
  * `bukkit.yml`
  * `spigot.yml`
  * `purpur.yml`
  * BlueMap config
* [ ] Store backup outside the server machine.
* [ ] Name backup clearly, for example:
  `isracraft-before-mvp-changes-2026-05-25`

**Priority:** Critical

---

### 0.3 Create a staging/test server

* [ ] Duplicate the current server into a test directory.
* [ ] Use a different port.
* [ ] Test plugins there before installing on the live server.
* [ ] Keep the live server stable while experimenting.

**Priority:** High

---

## Phase 1 — Decide MVP Scope

### 1.1 Do not build all of Israel first

* [ ] Pick **one small playable region**.
* [ ] Avoid starting with 10+ regions.
* [ ] Avoid 40+ quests at first.
* [ ] Define a 30–60 minute playable demo.

**Recommended MVP region options:**

### Option A — Ben Gurion Airport → Jerusalem

Best for educational storytelling.

Includes:

* Ben Gurion Airport spawn
* Road/path to Jerusalem
* Old City entrance
* Western Wall area
* Market/shuk area
* 5–7 quests

### Option B — Tel Aviv → Jaffa

Best for easier building and modern/ancient contrast.

Includes:

* Beach
* Tel Aviv street
* Bauhaus building
* Jaffa port
* 4–6 quests

### Option C — Dead Sea → Masada

Best for dramatic landscape.

Includes:

* Desert terrain
* Dead Sea
* Qumran cave
* Masada fortress
* Sunrise climb quest
* 5–7 quests

**My recommendation:** Start with **Ben Gurion Airport → Jerusalem**, because your project already mentions spawn at Ben Gurion Airport, but it is only partially configured .

---

### 1.2 Define MVP success criteria

* [ ] Player joins the server.
* [ ] Player spawns in a recognizable location.
* [ ] Player meets an NPC.
* [ ] Player receives a clear first quest.
* [ ] Player follows signs/markers to the next location.
* [ ] Player completes at least 5 quests.
* [ ] Player receives rewards.
* [ ] Player understands the educational message.
* [ ] Admin can reset/test quests.
* [ ] Built areas are protected from griefing.

**Priority:** Critical

---

## Phase 2 — Fix Core Plugin Stack

The report says BetonQuest was removed because it crashes, Citizens is not installed, and WorldGuard is missing . These are major blockers.

---

### 2.1 Install WorldGuard

* [ ] Confirm WorldEdit is working.
* [ ] Download compatible WorldGuard version.
* [ ] Install WorldGuard on staging server first.
* [ ] Restart server.
* [ ] Run `/plugins` and confirm WorldGuard loads.
* [ ] Test region creation.
* [ ] Create first test region:

  * `spawn_airport`
* [ ] Set flags:

  * `build deny`
  * `pvp deny`
  * `mob-spawning deny`
  * `creeper-explosion deny`
  * `tnt deny`
* [ ] Test with non-OP player.

**Priority:** Critical
**Dependency:** WorldEdit

---

### 2.2 Install LuckPerms

Even though it is not in the current report, it should be added.

* [ ] Install LuckPerms.
* [ ] Create groups:

  * `owner`
  * `admin`
  * `builder`
  * `guide`
  * `player`
* [ ] Give owner all permissions.
* [ ] Give builders WorldEdit permissions only in controlled areas.
* [ ] Give players normal gameplay permissions.
* [ ] Test permissions with a non-OP account.
* [ ] Avoid relying on OP for normal administration.

**Priority:** High

---

### 2.3 Choose NPC plugin

Current report says Citizens is not installed and FancyNPCs or similar is needed .

Recommended order:

1. FancyNPCs
2. ZNPCsPlus
3. Citizens, only if compatible

Tasks:

* [ ] Check compatibility with your actual server version.
* [ ] Install on staging server.
* [ ] Spawn one test NPC.
* [ ] Add display name.
* [ ] Add skin if supported.
* [ ] Add click interaction.
* [ ] Connect NPC click to a command.
* [ ] Test with non-OP player.

**Priority:** Critical

---

### 2.4 Choose quest system

BetonQuest is currently missing because it crashes .

Options:

* [ ] Test **Quests** plugin.
* [ ] Test **NotQuests**.
* [ ] Test simple NPC + command + scoreboard system.
* [ ] Consider downgrading server version if BetonQuest is essential.
* [ ] Pick one system for MVP.
* [ ] Do not design 40 quests before one quest works.

**Recommended MVP choice:**
Use a simpler quest plugin first. Get 5 quests working before returning to BetonQuest-level complexity.

**Priority:** Critical

---

## Phase 3 — World / Terrain Creation

The biggest content blocker is that the actual map is only flat grass, with no terrain, buildings, or landmarks .

---

### 3.1 Decide terrain strategy

Choose one:

### Strategy A — WorldPainter heightmap import

Best for real terrain.

* [ ] Find or generate Israel heightmap.
* [ ] Decide scale, for example 1:200.
* [ ] Import into WorldPainter.
* [ ] Paint biomes manually:

  * Mediterranean coast
  * Judean hills
  * Judean desert
  * Galilee
  * Golan
  * Negev
* [ ] Export Minecraft world.
* [ ] Import into server.
* [ ] Render in BlueMap.

### Strategy B — Manual MVP build

Best for fastest playable demo.

* [ ] Keep current world.
* [ ] Use WorldEdit to create only the MVP area.
* [ ] Build airport, road, Jerusalem entrance, and quest areas.
* [ ] Replace later with full terrain.

### Strategy C — Hybrid

Best practical option.

* [ ] Build MVP manually now.
* [ ] Prepare full WorldPainter map separately.
* [ ] Move MVP builds into final world later with schematics.

**My recommendation:** Use **Strategy C**.

---

### 3.2 Create MVP world

* [ ] Create a new world called `isracraft_mvp`.
* [ ] Keep old world as backup.
* [ ] Set world type according to chosen terrain strategy.
* [ ] Set default game mode to Adventure.
* [ ] Disable random spawn.
* [ ] Set spawn point at Ben Gurion Airport.
* [ ] Confirm spawn is not still default/unconfigured.

Current spawn is only partially done, so this should be fixed early .

---

### 3.3 Build Ben Gurion Airport spawn

* [ ] Build small arrival hall.
* [ ] Add clear welcome sign.
* [ ] Add first NPC: “Guide”.
* [ ] Add map board.
* [ ] Add tutorial signs:

  * How to talk to NPCs
  * How to start quests
  * How to use map
  * Server rules
* [ ] Add protected region.
* [ ] Add BlueMap marker.

**Minimum build size:** small but polished.

---

### 3.4 Build path from airport to Jerusalem

* [ ] Create road/path.
* [ ] Add signs or visual markers.
* [ ] Add 1–2 small points of interest.
* [ ] Add optional educational signs.
* [ ] Prevent players from getting lost.
* [ ] Add invisible barriers or natural boundaries if needed.

---

### 3.5 Build first Jerusalem area

* [ ] Build Old City gate.
* [ ] Build small market area.
* [ ] Build Western Wall-inspired area.
* [ ] Build 2–3 alleys.
* [ ] Add NPC locations.
* [ ] Add quest interaction areas.
* [ ] Add WorldGuard regions.
* [ ] Add BlueMap labels.

---

## Phase 4 — First NPCs

The final project wants 32+ NPCs, but the MVP should start with 5.

---

### 4.1 MVP NPC list

* [ ] Airport Guide
* [ ] Jerusalem Historian
* [ ] Market Vendor
* [ ] Western Wall Archaeologist
* [ ] Final Quest Guide

---

### 4.2 NPC: Airport Guide

* [ ] Place at airport spawn.
* [ ] Add name.
* [ ] Add welcome dialogue.
* [ ] Explain the goal of the server.
* [ ] Start Quest 1.
* [ ] Give player first item/map/book.

---

### 4.3 NPC: Jerusalem Historian

* [ ] Place near Old City entrance.
* [ ] Explain Jerusalem’s historical importance.
* [ ] Start Quest 2.
* [ ] Send player to find landmarks.

---

### 4.4 NPC: Market Vendor

* [ ] Place in shuk area.
* [ ] Teach culture/food/trade.
* [ ] Start collection or delivery quest.
* [ ] Reward player with item or currency.

---

### 4.5 NPC: Archaeologist

* [ ] Place near Western Wall-inspired area.
* [ ] Teach archaeology/history.
* [ ] Start investigation quest.
* [ ] Require player to inspect 3 locations.

---

### 4.6 NPC: Final Guide

* [ ] Place at end of MVP route.
* [ ] Summarize what player learned.
* [ ] Give completion reward.
* [ ] Tell player more regions are coming soon.

---

## Phase 5 — First Quest Chain

The report says 40+ quests are designed, but zero are deployed . Start with 5 working quests.

---

### Quest 1 — Arrival in Israel

* [ ] Trigger: talk to Airport Guide.
* [ ] Objective: read welcome board.
* [ ] Objective: collect travel map/book.
* [ ] Objective: follow signs to exit.
* [ ] Reward: small item, XP, or title.
* [ ] Completion message: introduces journey to Jerusalem.

---

### Quest 2 — Road to Jerusalem

* [ ] Trigger: complete Quest 1.
* [ ] Objective: travel along marked route.
* [ ] Objective: visit 2 checkpoints.
* [ ] Add simple facts at each checkpoint.
* [ ] Reward: unlock Jerusalem Historian NPC.

---

### Quest 3 — Gates of the Old City

* [ ] Trigger: talk to Jerusalem Historian.
* [ ] Objective: find Old City gate.
* [ ] Objective: answer simple question or click marker.
* [ ] Reward: access to market area.

---

### Quest 4 — Life in the Shuk

* [ ] Trigger: talk to Market Vendor.
* [ ] Objective: collect 3 items from stalls.
* [ ] Objective: return to vendor.
* [ ] Teach culture, trade, food, languages.
* [ ] Reward: food item or local token.

---

### Quest 5 — Stones of Memory

* [ ] Trigger: talk to Archaeologist.
* [ ] Objective: inspect 3 historical markers.
* [ ] Objective: return to Archaeologist.
* [ ] Reward: MVP completion badge/title.
* [ ] End message: invites player to future regions.

---

## Phase 6 — Protection and Game Rules

### 6.1 Global server rules

* [ ] Set default game mode to Adventure.
* [ ] Disable unwanted block breaking.
* [ ] Disable fire spread.
* [ ] Disable TNT.
* [ ] Disable creeper terrain damage.
* [ ] Decide whether mobs should spawn.
* [ ] Disable PvP in educational areas.
* [ ] Set difficulty intentionally.

---

### 6.2 Region protection

Create protected regions:

* [ ] `airport_spawn`
* [ ] `airport_exit`
* [ ] `jerusalem_road`
* [ ] `old_city_gate`
* [ ] `shuk`
* [ ] `western_wall_area`
* [ ] `mvp_final_area`

For each region:

* [ ] Build deny.
* [ ] PvP deny.
* [ ] Mob griefing deny.
* [ ] Entry allowed.
* [ ] Interactions allowed only where needed.
* [ ] Test with normal player.

---

## Phase 7 — BlueMap Improvements

BlueMap is already working on port 8123 , but it should show meaningful locations.

### 7.1 Render MVP world

* [ ] Confirm BlueMap sees the correct world.
* [ ] Render `isracraft_mvp`.
* [ ] Remove or hide unused worlds if confusing.
* [ ] Check map in browser.

---

### 7.2 Add markers

Add BlueMap markers for:

* [ ] Ben Gurion Airport
* [ ] Road to Jerusalem
* [ ] Old City Gate
* [ ] Shuk
* [ ] Western Wall area
* [ ] MVP completion point

---

### 7.3 Add public map instructions

* [ ] Add sign at spawn with map URL.
* [ ] Add Discord/WhatsApp/community link if relevant.
* [ ] Add “Use the web map if you get lost” instruction.

---

## Phase 8 — Player Onboarding

### 8.1 First-join experience

* [ ] Create welcome message.
* [ ] Give starter book.
* [ ] Add rules book.
* [ ] Add compass or guide item.
* [ ] Teleport first-time players to airport spawn.
* [ ] Prevent players from spawning randomly.

---

### 8.2 Starter book content

Include:

* [ ] Welcome to IsraCraft.
* [ ] What the project is.
* [ ] How to talk to NPCs.
* [ ] How to follow quests.
* [ ] How to use BlueMap.
* [ ] Server rules.
* [ ] What to do if stuck.

---

### 8.3 Anti-confusion checks

* [ ] Is the first NPC visible immediately?
* [ ] Is the first objective obvious?
* [ ] Can a child understand where to go?
* [ ] Are there too many signs?
* [ ] Are quest messages too long?
* [ ] Can the player recover if they leave the path?

---

## Phase 9 — Content Quality

### 9.1 Educational accuracy

* [ ] Review all historical facts.
* [ ] Avoid political overloading in MVP.
* [ ] Keep explanations short.
* [ ] Use age-appropriate language.
* [ ] Separate “history”, “culture”, and “geography” facts.
* [ ] Avoid turning the game into a textbook.

---

### 9.2 Dialogue writing

For each NPC:

* [ ] Opening line.
* [ ] Quest explanation.
* [ ] Hint if player is stuck.
* [ ] Completion line.
* [ ] Short educational fact.
* [ ] Reward message.

---

### 9.3 Quest design quality

Each quest should have:

* [ ] Clear start.
* [ ] Clear objective.
* [ ] Clear location.
* [ ] Clear reward.
* [ ] No dependency on guessing.
* [ ] No long walking without content.
* [ ] At least one interesting moment.

---

## Phase 10 — Admin Tools

### 10.1 Admin commands

* [ ] Add warps:

  * `/warp airport`
  * `/warp jerusalem`
  * `/warp shuk`
  * `/warp testquest`
* [ ] Add admin-only test area.
* [ ] Add command to reset player quest progress if plugin supports it.
* [ ] Add command blocks only if safe and controlled.
* [ ] Document all admin commands.

---

### 10.2 Builder workflow

* [ ] Create `builder` permission group.
* [ ] Give WorldEdit access only to trusted users.
* [ ] Save important builds as schematics.
* [ ] Create folder:

  * `/schematics/isracraft/airport`
  * `/schematics/isracraft/jerusalem`
  * `/schematics/isracraft/props`
* [ ] Version builds by date.

---

## Phase 11 — Testing

### 11.1 Technical test

* [ ] Join as OP.
* [ ] Join as regular player.
* [ ] Confirm spawn works.
* [ ] Confirm Adventure mode works.
* [ ] Confirm no block breaking in protected areas.
* [ ] Confirm NPCs load.
* [ ] Confirm quests start.
* [ ] Confirm quests complete.
* [ ] Confirm rewards work.
* [ ] Confirm BlueMap renders.

---

### 11.2 Gameplay test

Ask 3–5 testers to play without help.

Observe:

* [ ] Do they know where to go first?
* [ ] Do they understand the quest?
* [ ] Do they read the NPC dialogue?
* [ ] Do they get bored?
* [ ] Do they get lost?
* [ ] Do they try to break blocks?
* [ ] Do they ask “what now?”
* [ ] Do they finish the MVP?

---

### 11.3 Bug report template

Create a simple form:

```markdown
# IsraCraft Bug Report

Player name:
Date:
Location:
Quest:
What happened:
What should have happened:
Screenshot/video:
Severity:
- Low
- Medium
- High
- Critical
```

---

## Phase 12 — Public Demo Preparation

### 12.1 Before inviting players

* [ ] Backup server.
* [ ] Restart server.
* [ ] Check `/plugins`.
* [ ] Check console errors.
* [ ] Check BlueMap.
* [ ] Test first quest.
* [ ] Test protections.
* [ ] Confirm max players.
* [ ] Confirm whitelist decision.

---

### 12.2 Whitelist or open?

For first test:

* [ ] Enable whitelist.
* [ ] Add only testers.
* [ ] Keep server small.
* [ ] Collect feedback.
* [ ] Fix issues.
* [ ] Only then open wider.

---

## Phase 13 — After MVP

Only after the first region works:

### 13.1 Expand to second region

Recommended second region:

* [ ] Dead Sea
* [ ] Masada
* [ ] Qumran

Why:

* Strong geography.
* Strong history.
* Visually different from Jerusalem.
* Good quest potential.

---

### 13.2 Add 5–10 more quests

* [ ] Dead Sea Scrolls quest.
* [ ] Masada climb quest.
* [ ] Desert survival quest.
* [ ] Archaeology quest.
* [ ] Final region quest.

---

### 13.3 Add more NPCs

* [ ] Desert guide.
* [ ] Archaeologist.
* [ ] Roman soldier/historian.
* [ ] Qumran scholar.
* [ ] Masada guide.

---

## Phase 14 — Long-Term Full Project

After MVP and second region:

* [ ] Full Israel terrain.
* [ ] Tel Aviv/Jaffa.
* [ ] Haifa.
* [ ] Acre.
* [ ] Galilee.
* [ ] Golan Heights.
* [ ] Eilat.
* [ ] Negev.
* [ ] 32+ NPCs.
* [ ] 40+ quests.
* [ ] Player progression.
* [ ] Badges/titles.
* [ ] Educational teacher mode.
* [ ] Guided classroom version.
* [ ] Website or landing page.
* [ ] Trailer video.

---

# Immediate Next 10 Tasks

Do these first:

1. [ ] Confirm the real Minecraft/Purpur version.
2. [ ] Backup the entire server.
3. [ ] Create staging/test server.
4. [ ] Decide MVP region: I recommend **Ben Gurion Airport → Jerusalem**.
5. [ ] Install WorldGuard.
6. [ ] Install LuckPerms.
7. [ ] Install and test FancyNPCs or ZNPCsPlus.
8. [ ] Choose one quest plugin and create one working test quest.
9. [ ] Create `isracraft_mvp` world.
10. [ ] Build the airport spawn with one NPC and one quest.

**Main rule:** do not build 40 quests yet. Build **one beautiful playable route with 5 working quests**.
