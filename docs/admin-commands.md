# Admin Commands Guide

How to manage players, the world, and the server — both in-game and remotely.

---

## Becoming OP (Admin)

Once you know your Minecraft username, run this from your PC:
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\op-player.py YourUsername
```
Your Minecraft username is shown in the **Minecraft Launcher** top-right, or in **Settings → Account**.

> OP level 4 = full admin. You can use all commands in-game with `/`.

---

## In-Game Commands (type these in chat while playing)

### Essential Commands

| Command | What it does |
|---------|-------------|
| `/gamemode survival` | Switch to survival mode |
| `/gamemode creative` | Switch to creative mode (fly, infinite blocks) |
| `/gamemode adventure` | Switch to adventure mode |
| `/gamemode spectator` | Invisible spectator mode |
| `/tp PlayerName` | Teleport to a player |
| `/tp X Y Z` | Teleport to coordinates (e.g. `/tp 0 64 0`) |
| `/tphere PlayerName` | Bring a player to you |
| `/god` | Toggle invincibility (requires EssentialsX) |
| `/fly` | Toggle flight (requires EssentialsX) |
| `/heal` | Heal yourself to full health |
| `/feed` | Fill your hunger bar |
| `/time set day` | Set time to daytime |
| `/time set night` | Set time to night |
| `/weather clear` | Clear weather |
| `/weather rain` | Start rain |

### Player Management

| Command | What it does |
|---------|-------------|
| `/op PlayerName` | Make a player admin |
| `/deop PlayerName` | Remove admin from a player |
| `/kick PlayerName reason` | Kick a player |
| `/ban PlayerName reason` | Permanently ban a player |
| `/ban-ip PlayerName` | Ban by IP address |
| `/pardon PlayerName` | Unban a player |
| `/mute PlayerName` | Mute a player (EssentialsX) |
| `/unmute PlayerName` | Unmute a player |
| `/msg PlayerName text` | Private message a player |
| `/broadcast message` | Send message to all players |
| `/list` | Show all online players |

### World & Items

| Command | What it does |
|---------|-------------|
| `/give PlayerName item_id amount` | Give items (e.g. `/give Notch diamond 64`) |
| `/clear PlayerName` | Clear a player's inventory |
| `/enchant enchantment level` | Enchant held item (e.g. `/enchant sharpness 5`) |
| `/effect PlayerName effect duration` | Apply a potion effect |
| `/kill PlayerName` | Kill a player (keeps inventory if keepInventory=true) |
| `/spawnpoint` | Set your spawn point |
| `/setworldspawn` | Set the world's default spawn |
| `/difficulty peaceful` | Change difficulty |
| `/gamerule keepInventory true` | Players keep items on death |
| `/gamerule doDaylightCycle false` | Freeze time |
| `/gamerule doWeatherCycle false` | Freeze weather |

### WorldEdit Commands (building & terrain)

| Command | What it does |
|---------|-------------|
| `//wand` | Get the WorldEdit selection tool (wooden axe) |
| `//set stone` | Fill selection with stone |
| `//replace dirt grass` | Replace dirt with grass in selection |
| `//copy` | Copy selection |
| `//paste` | Paste copied selection |
| `//undo` | Undo last WorldEdit action |
| `//sphere stone 5` | Create a stone sphere radius 5 |
| `//cylinder stone 10 5` | Create a stone cylinder |
| `//fill stone` | Fill an area below you |

### WorldGuard Commands (region protection)

| Command | What it does |
|---------|-------------|
| `/rg define regionname` | Define a region from WorldEdit selection |
| `/rg info regionname` | Show region info |
| `/rg list` | List all regions |
| `/rg flag regionname pvp deny` | Disable PVP in region |
| `/rg flag regionname mob-spawning deny` | No mob spawning |
| `/rg flag regionname build deny` | Nobody can build |
| `/rg addmember regionname PlayerName` | Allow player to build in region |
| `/rg addowner regionname PlayerName` | Make player region owner |
| `/rg remove regionname` | Delete a region |

---

## Remote Commands (from your PC without being in-game)

### Via SSH + docker exec
```powershell
# Template - replace COMMAND with any server command (without the / slash):
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli COMMAND"

# Examples:
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli op Nissan"
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli ban Griefer"
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli say Server restarts in 5 minutes"
ssh -i C:\Users\meirh\.ssh\isracraft_key ubuntu@82.70.217.224 "sudo docker exec isracraft rcon-cli save-all"
```

### Via op-player.py script (recommended for opping)
```powershell
python C:\Users\meirh\Git\IsraCraft\scripts\op-player.py PlayerUsername
```

---

## EssentialsX Commands Reference

EssentialsX is installed and adds many quality-of-life commands.

| Command | What it does |
|---------|-------------|
| `/home` | Teleport to your home |
| `/sethome` | Set your home to current location |
| `/back` | Return to last location |
| `/spawn` | Teleport to world spawn |
| `/setspawn` | Set world spawn to your location |
| `/tpa PlayerName` | Request teleport to player |
| `/tpaccept` | Accept teleport request |
| `/warp WarpName` | Teleport to a named warp |
| `/setwarp WarpName` | Create a warp at your location |
| `/warps` | List all warps |
| `/nick PlayerName NewNick` | Give player a nickname |
| `/balance` | Check your in-game money |
| `/pay PlayerName amount` | Pay another player |
| `/kit KitName` | Get a kit of items |
| `/createkit KitName delay` | Create a kit from your inventory |
| `/ec PlayerName` | Open another player's ender chest |
| `/invsee PlayerName` | View another player's inventory |
| `/sudo PlayerName command` | Force a player to run a command |
| `/vanish` | Become invisible to players |
| `/afk` | Mark yourself as AFK |
| `/repair` | Repair held item |
| `/trash` | Open a trash can |
| `/speed 5` | Set walk/fly speed (1-10) |
| `/ext` | Extinguish fire on yourself |

---

## Permissions & Ranks

By default, only OPs can use most commands. To give non-OP players specific permissions, you need a permissions plugin like **LuckPerms**.

Basic setup without LuckPerms — just use `/op` for trusted players.

With LuckPerms (if you install it):
```
/lp user PlayerName permission set essentials.home true   # give /home
/lp user PlayerName permission set essentials.warp true   # give /warp
/lp group default permission set essentials.fly false      # deny fly for all
```

---

## Common Item IDs for /give

| Item | ID |
|------|----|
| Diamond | `diamond` |
| Diamond sword | `diamond_sword` |
| Netherite sword | `netherite_sword` |
| Elytra | `elytra` |
| Enchanted golden apple | `enchanted_golden_apple` |
| Spawner | `spawner` |
| Command block | `command_block` |
| Stone | `stone` |
| Oak log | `oak_log` |
| Obsidian | `obsidian` |

Full list: https://minecraft.wiki/w/Java_Edition_data_values
