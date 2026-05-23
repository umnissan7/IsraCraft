# Israel Map Creation Guide (WorldPainter)

## Overview
Create a detailed Israel-shaped Minecraft world using FREE tools.

## Step 1: Get Heightmap Data

### Option A: terrain.party (Easiest)
1. Go to https://terrain.party/
2. Navigate to Israel
3. Download the heightmap PNG files
4. You'll need multiple tiles to cover all of Israel

### Option B: SRTM Data (More Detailed)
1. Go to https://dwtkns.com/srtm30m/
2. Download tiles covering Israel (N29E034 to N33E036)
3. These are 30m resolution elevation data (free from NASA)

### Option C: OpenTopography
1. Go to https://opentopography.org/
2. Select Israel region
3. Download DEM data as GeoTIFF

## Step 2: WorldPainter Setup

1. Download WorldPainter from https://www.worldpainter.net/
2. Create new world:
   - Dimensions: ~4700 x 1500 blocks (at 1:100 scale)
   - Or for playable size: ~2350 x 750 blocks (1:200 scale)
   - Max height: 256 (or 320 for 1.18+ worlds)

3. Import heightmap:
   - File → Import → Height Map
   - Select your downloaded heightmap
   - Set scale appropriately
   - Water level: 63 (sea level)

## Step 3: Biome Painting

Paint biomes to match Israel's real geography:

| Real Location | Minecraft Biome | Notes |
|---|---|---|
| Mediterranean Coast | Beach + Plains | Sandy shores |
| Coastal Plain | Plains | Flat farmland |
| Galilee (North) | Forest / Birch Forest | Green hills |
| Golan Heights | Windswept Hills | Elevated plateau |
| Mount Hermon | Snowy Peaks | Snow-capped |
| Jordan Valley | Savanna | Hot, dry |
| Judean Hills | Forest | Rocky terrain |
| Jerusalem area | Plains + Stone | Ancient city feel |
| Dead Sea | Deep Ocean (depressed) | Lowest point |
| Negev Desert | Desert | Southern half |
| Arava Valley | Badlands | Red/orange terrain |
| Eilat/Red Sea | Warm Ocean | Coral reefs |
| Sea of Galilee | River/Lake | Freshwater |

## Step 4: Key Landmarks to Build

### Cities (mark locations for later building)
- **Tel Aviv** - Modern city on coast (glass, concrete, quartz)
- **Jerusalem** - Old City walls, Dome, Western Wall (sandstone, gold blocks)
- **Haifa** - Port city, Bahai Gardens (terraced gardens)
- **Eilat** - Resort town (colorful concrete, pools)
- **Beer Sheva** - Desert city (sandstone, terracotta)
- **Nazareth** - Historic town (cobblestone, stone bricks)
- **Tiberias** - Lakeside town (stone, wood)

### Natural Landmarks
- **Dead Sea** - At y=30 (well below sea level), with salt formations
- **Mount Hermon** - Highest point, y=200+ with snow
- **Sea of Galilee** - Large lake at y=60
- **Ramon Crater (Makhtesh)** - Massive crater in Negev
- **Banias Waterfall** - Water feature in north
- **Ein Gedi** - Oasis near Dead Sea
- **Red Sea coral** - Underwater builds near Eilat

### Historical Sites
- **Masada** - Fortress on mesa above Dead Sea
- **Caesarea** - Roman ruins on coast
- **Acre (Akko)** - Crusader fortress
- **Megiddo** - Ancient tell/mound

## Step 5: Export & Install

1. In WorldPainter: File → Export → Export as Minecraft world
2. Choose format: Anvil (1.13+)
3. Export to a folder named `israel`
4. Copy the `israel` folder to your server directory
5. In server.properties, set: `level-name=israel`

## Step 6: Fine-Tuning In-Game

After first server start, use WorldEdit to refine:
```
//wand                    # Get WorldEdit wand
//set stone_bricks        # Build structures
//replace sand sandstone  # Replace terrain
//copy                    # Copy structures
//paste                   # Paste structures
```

## Recommended Scale

For a playable server with detail:
- **1:200 scale** - Israel fits in ~2350x750 blocks
- Good balance between recognizable shape and gameplay
- Fast travel with horses/elytra between cities
- Room for detailed city builds at key locations

## Custom Trees & Vegetation

Use WorldPainter's custom tree/object system:
- Olive trees (custom oak variant) - throughout
- Date palms (jungle tree variant) - Jordan Valley, Negev oases
- Pine/Cypress (spruce variant) - Northern forests
- Sabra cactus - Desert areas
