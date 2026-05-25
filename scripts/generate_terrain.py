"""
IsraCraft Map Generator - Creates Israel terrain from real elevation data.
Generates Minecraft Anvil region files (.mca) directly.
Uses simplified elevation model based on Israel's actual geography.

Scale: 1:100 (Israel = ~4400x1340 blocks)
Israel real: ~470km N-S, ~135km W-E at widest

Coordinate mapping (Minecraft X=East, Z=South):
  - X axis: West(34.2°E) to East(35.9°E) = ~170km / 100 = 1700 blocks
  - Z axis: North(33.35°N) to South(29.49°N) = ~430km / 100 = 4300 blocks
  
Origin (0,0) = Northwest corner (approx Rosh HaNikra)
"""
import struct
import zlib
import os
import sys
import math
import json
import time

# ============== CONFIG ==============
SCALE = 100  # 1:100 scale
OUTPUT_DIR = "/opt/minecraft/israel/dimensions/minecraft/overworld/region"
SEA_LEVEL = 63
WATER_LEVEL = 63

# Israel bounding box
LAT_NORTH = 33.35
LAT_SOUTH = 29.49
LON_WEST = 34.20
LON_EAST = 35.90

# Dimensions in blocks
WIDTH_BLOCKS = int((LON_EAST - LON_WEST) * 111000 / SCALE)   # ~1886 blocks
HEIGHT_BLOCKS = int((LAT_NORTH - LAT_SOUTH) * 111000 / SCALE) # ~4286 blocks

print(f"Map size: {WIDTH_BLOCKS} x {HEIGHT_BLOCKS} blocks")
print(f"Region files needed: {math.ceil(WIDTH_BLOCKS/512)} x {math.ceil(HEIGHT_BLOCKS/512)}")

# ============== ELEVATION MODEL ==============
# Simplified Israel elevation profile based on real geography
# Uses key reference points and interpolation

# Key elevation points (lat, lon, elevation_meters)
ELEVATION_POINTS = [
    # Mount Hermon (highest)
    (33.30, 35.77, 2236),
    # Golan Heights
    (32.90, 35.75, 900), (33.00, 35.80, 1000),
    # Galilee mountains
    (32.95, 35.50, 600), (32.80, 35.40, 500),
    # Mount Meron
    (32.99, 35.40, 1208),
    # Sea of Galilee (low)
    (32.82, 35.58, -212),
    # Haifa / Carmel
    (32.75, 35.00, 400), (32.80, 34.98, 300),
    # Coastal plain (flat, low)
    (32.00, 34.78, 20), (31.50, 34.50, 30), (31.00, 34.60, 40),
    # Tel Aviv coast
    (32.08, 34.77, 10),
    # Jerusalem hills
    (31.77, 35.23, 800), (31.75, 35.20, 750),
    # Mount of Olives
    (31.78, 35.25, 826),
    # Dead Sea (lowest on Earth)
    (31.50, 35.47, -430), (31.30, 35.45, -420), (31.70, 35.48, -400),
    # Judean Desert
    (31.40, 35.30, 200), (31.60, 35.35, 300),
    # Masada
    (31.32, 35.35, 60),
    # Negev highlands
    (30.85, 34.80, 500), (30.60, 34.90, 600),
    # Makhtesh Ramon
    (30.60, 34.80, 200),  # crater floor
    (30.63, 34.75, 600),  # crater rim
    (30.57, 34.85, 600),  # crater rim
    # Arava Valley
    (30.00, 35.10, 100), (29.80, 35.00, 50),
    # Eilat (sea level)
    (29.55, 34.95, 10),
    # Mediterranean Sea
    (32.50, 34.40, -5), (31.50, 34.30, -5), (30.50, 34.20, -5),
]

# ============== BIOME DEFINITIONS ==============
# Biome IDs for Minecraft 26.1.2
BIOME_OCEAN = "minecraft:ocean"
BIOME_DEEP_OCEAN = "minecraft:deep_ocean"
BIOME_BEACH = "minecraft:beach"
BIOME_PLAINS = "minecraft:plains"
BIOME_FOREST = "minecraft:forest"
BIOME_DESERT = "minecraft:desert"
BIOME_BADLANDS = "minecraft:badlands"
BIOME_SAVANNA = "minecraft:savanna"
BIOME_SNOWY_PEAKS = "minecraft:frozen_peaks"
BIOME_WINDSWEPT_HILLS = "minecraft:windswept_hills"
BIOME_WARM_OCEAN = "minecraft:warm_ocean"
BIOME_RIVER = "minecraft:river"

def get_biome(lat, lon, elevation):
    """Determine biome based on geographic position and elevation."""
    # Mediterranean Sea (west of coastline)
    if lon < 34.40 and lat > 31.0:
        return BIOME_OCEAN
    if lon < 34.50 and lat > 30.5:
        return BIOME_OCEAN
    if lon < 34.55 and lat < 30.5:
        return BIOME_OCEAN
    
    # Dead Sea
    if 31.0 < lat < 31.8 and 35.35 < lon < 35.55 and elevation < -200:
        return BIOME_DEEP_OCEAN
    
    # Sea of Galilee
    if 32.7 < lat < 32.9 and 35.5 < lon < 35.65:
        return BIOME_RIVER
    
    # Red Sea (Eilat)
    if lat < 29.55 and lon > 34.90:
        return BIOME_WARM_OCEAN
    
    # Beach (coastal strip)
    if elevation < 15 and elevation >= 0:
        if lon < 34.80:
            return BIOME_BEACH
    
    # Mount Hermon (snow)
    if elevation > 1800:
        return BIOME_SNOWY_PEAKS
    
    # Golan/Galilee highlands
    if elevation > 500 and lat > 32.5:
        return BIOME_WINDSWEPT_HILLS
    
    # Galilee forests
    if lat > 32.5 and lon < 35.50 and elevation > 200:
        return BIOME_FOREST
    
    # Jerusalem/Judean hills (forests)
    if 31.5 < lat < 32.2 and 35.0 < lon < 35.35 and elevation > 400:
        return BIOME_FOREST
    
    # Coastal plain
    if elevation < 100 and lon < 34.90 and lat > 31.0:
        return BIOME_PLAINS
    
    # Negev desert (south of ~31°N)
    if lat < 31.0 and lon < 35.2:
        if elevation > 400:
            return BIOME_BADLANDS  # Makhtesh Ramon area
        return BIOME_DESERT
    
    # Arava valley
    if lat < 31.0 and lon > 35.0:
        return BIOME_DESERT
    
    # Jordan Valley
    if lon > 35.40 and lat > 31.5 and elevation < 0:
        return BIOME_SAVANNA
    
    # Default: plains
    return BIOME_PLAINS


def get_elevation(lat, lon):
    """Get elevation at a point using inverse distance weighting from reference points."""
    # Check if in sea
    if lon < 34.40 and lat > 31.0:
        return -20
    if lon < 34.50 and lat > 30.5 and lat > 31.0:
        return -20
        
    total_weight = 0
    weighted_elev = 0
    
    for plat, plon, pelev in ELEVATION_POINTS:
        dist = math.sqrt((lat - plat)**2 + (lon - plon)**2)
        if dist < 0.001:
            return pelev
        weight = 1.0 / (dist ** 2.5)  # Higher power = more local influence
        weighted_elev += weight * pelev
        total_weight += weight
    
    return weighted_elev / total_weight if total_weight > 0 else 0


def lat_lon_to_blocks(lat, lon):
    """Convert lat/lon to Minecraft block coordinates."""
    x = int((lon - LON_WEST) / (LON_EAST - LON_WEST) * WIDTH_BLOCKS)
    z = int((LAT_NORTH - lat) / (LAT_NORTH - LAT_SOUTH) * HEIGHT_BLOCKS)
    return x, z


def blocks_to_lat_lon(x, z):
    """Convert Minecraft block coordinates to lat/lon."""
    lon = LON_WEST + (x / WIDTH_BLOCKS) * (LON_EAST - LON_WEST)
    lat = LAT_NORTH - (z / HEIGHT_BLOCKS) * (LAT_NORTH - LAT_SOUTH)
    return lat, lon


def elevation_to_y(elevation_meters):
    """Convert real elevation to Minecraft Y coordinate."""
    # Map range: -430m (Dead Sea) to 2236m (Hermon) -> Y 20 to Y 180
    # Sea level (0m) -> Y 63
    if elevation_meters < 0:
        # Below sea level: map -430 to 0 => Y 20 to Y 63
        y = 20 + (elevation_meters + 430) / 430 * 43
    else:
        # Above sea level: map 0 to 2236 => Y 63 to Y 180
        y = 63 + (elevation_meters / 2236) * 117
    return max(1, min(250, int(y)))


# ============== Israel coastline (simplified polygon) ==============
# Points defining Israel's western coastline (lon values at different latitudes)
COASTLINE = [
    (33.05, 35.10),  # Rosh HaNikra
    (32.82, 34.96),  # Haifa
    (32.50, 34.88),  # Hadera
    (32.08, 34.77),  # Tel Aviv
    (31.80, 34.65),  # Ashdod
    (31.60, 34.56),  # Ashkelon
    (31.33, 34.35),  # Gaza border
    (31.20, 34.28),  # South
    (30.50, 34.30),  # Further south (Sinai border)
    (29.50, 34.90),  # Eilat
]

def is_land(lat, lon):
    """Check if a point is on land (inside Israel's approximate borders)."""
    # Very simplified: use coastline for western border
    # Eastern border roughly follows Jordan River / 35.7°E
    
    # Too far east
    if lon > 35.90:
        return False
    # Too far south-west (Sinai)
    if lat < 30.5 and lon < 34.50:
        return False
    if lat < 29.5:
        return False
    if lat > 33.35:
        return False
        
    # Check western coastline
    for i in range(len(COASTLINE) - 1):
        lat1, lon1 = COASTLINE[i]
        lat2, lon2 = COASTLINE[i + 1]
        if lat2 <= lat <= lat1:
            # Interpolate coastline longitude at this latitude
            t = (lat - lat2) / (lat1 - lat2)
            coast_lon = lon2 + t * (lon1 - lon2)
            if lon < coast_lon:
                return False
            break
    
    return True


# ============== NBT WRITING (simplified for anvil format) ==============

class NBTWriter:
    """Minimal NBT writer for chunk data."""
    
    def __init__(self):
        self.data = bytearray()
    
    def write_byte(self, v):
        self.data.extend(struct.pack('>b', v))
    
    def write_short(self, v):
        self.data.extend(struct.pack('>h', v))
    
    def write_int(self, v):
        self.data.extend(struct.pack('>i', v))
    
    def write_long(self, v):
        self.data.extend(struct.pack('>q', v))
    
    def write_string(self, s):
        encoded = s.encode('utf-8')
        self.write_short(len(encoded))
        self.data.extend(encoded)
    
    def write_tag_header(self, tag_type, name):
        self.data.extend(struct.pack('>b', tag_type))
        self.write_string(name)
    
    def get_bytes(self):
        return bytes(self.data)


def make_palette_entry(block_name):
    """Create a palette entry for a block."""
    nbt = NBTWriter()
    # TAG_Compound (unnamed in list)
    nbt.write_tag_header(8, "Name")  # TAG_String
    nbt.write_string(block_name)
    nbt.data.extend(b'\x00')  # End tag
    return nbt.get_bytes()


def pack_block_states(indices, bits_per_entry):
    """Pack block indices into long array."""
    if bits_per_entry < 4:
        bits_per_entry = 4
    entries_per_long = 64 // bits_per_entry
    num_longs = math.ceil(4096 / entries_per_long)
    longs = []
    
    for i in range(num_longs):
        val = 0
        for j in range(entries_per_long):
            idx = i * entries_per_long + j
            if idx < 4096:
                val |= (indices[idx] & ((1 << bits_per_entry) - 1)) << (j * bits_per_entry)
        longs.append(val)
    
    return longs


def generate_chunk_nbt(chunk_x, chunk_z, heightmap_func, biome_func):
    """
    Generate chunk NBT data in the modern (1.18+) format.
    This is a simplified version that creates basic terrain.
    """
    # We'll use the approach of generating raw section data
    # Minecraft 1.18+ chunk format with sections from Y=-4 to Y=20 (section indices -4 to 19)
    
    sections = []
    
    for section_y in range(-4, 20):  # -64 to 319
        base_y = section_y * 16
        
        # Build block palette and indices for this 16x16x16 section
        palette = ["minecraft:air"]
        block_indices = [0] * 4096  # 16*16*16
        has_blocks = False
        
        for local_y in range(16):
            world_y = base_y + local_y
            for local_z in range(16):
                for local_x in range(16):
                    world_x = chunk_x * 16 + local_x
                    world_z = chunk_z * 16 + local_z
                    
                    terrain_y = heightmap_func(world_x, world_z)
                    lat, lon = blocks_to_lat_lon(world_x, world_z)
                    land = is_land(lat, lon)
                    
                    block = "minecraft:air"
                    
                    if land:
                        if world_y < terrain_y - 5:
                            block = "minecraft:stone"
                        elif world_y < terrain_y - 1:
                            block = "minecraft:dirt"
                        elif world_y == terrain_y - 1:
                            elev = get_elevation(lat, lon)
                            biome = biome_func(lat, lon, elev)
                            if biome in (BIOME_DESERT, BIOME_BADLANDS):
                                block = "minecraft:sand"
                            elif biome == BIOME_SNOWY_PEAKS:
                                block = "minecraft:snow_block"
                            elif biome == BIOME_BEACH:
                                block = "minecraft:sand"
                            else:
                                block = "minecraft:grass_block"
                        elif world_y < WATER_LEVEL and terrain_y < WATER_LEVEL:
                            # Below water level in low areas
                            block = "minecraft:water"
                    else:
                        # Ocean/sea
                        if world_y < WATER_LEVEL:
                            block = "minecraft:water"
                        if world_y < WATER_LEVEL - 20:
                            block = "minecraft:gravel"
                        if world_y == 0:
                            block = "minecraft:bedrock"
                    
                    # Bedrock at bottom
                    if world_y == -64:
                        block = "minecraft:bedrock"
                    
                    if block != "minecraft:air":
                        has_blocks = True
                        if block not in palette:
                            palette.append(block)
                        idx = palette.index(block)
                        # Index in section: y*256 + z*16 + x
                        block_indices[local_y * 256 + local_z * 16 + local_x] = idx
        
        if has_blocks:
            sections.append({
                'y': section_y,
                'palette': palette,
                'block_indices': block_indices,
            })
    
    return sections


# Since writing proper NBT/Anvil files is complex, we'll use an alternative approach:
# Generate the world using Minecraft commands (fill/setblock) via a function file
# This is more reliable than trying to write binary .mca files directly.

def generate_mcfunction():
    """Generate .mcfunction files that build the terrain using /fill commands."""
    
    print("Generating terrain commands...")
    print(f"This will create fill commands for {WIDTH_BLOCKS}x{HEIGHT_BLOCKS} area")
    
    # We'll generate the terrain in 16x16 chunk columns 
    # Each command fills a 16x1x16 layer
    
    functions = []
    cmd_count = 0
    func_idx = 0
    current_cmds = []
    
    # Process in 32x32 block areas for reasonable file sizes
    STEP = 32
    
    for start_z in range(0, HEIGHT_BLOCKS, STEP):
        for start_x in range(0, WIDTH_BLOCKS, STEP):
            end_x = min(start_x + STEP - 1, WIDTH_BLOCKS - 1)
            end_z = min(start_z + STEP - 1, HEIGHT_BLOCKS - 1)
            
            # Get average elevation for this area
            mid_x = (start_x + end_x) // 2
            mid_z = (start_z + end_z) // 2
            lat, lon = blocks_to_lat_lon(mid_x, mid_z)
            
            if not is_land(lat, lon):
                # Ocean fill
                current_cmds.append(f"fill {start_x} 1 {start_z} {end_x} {WATER_LEVEL-1} {end_z} minecraft:water")
                current_cmds.append(f"fill {start_x} 0 {start_z} {end_x} 0 {end_z} minecraft:gravel")
                cmd_count += 2
            else:
                elev = get_elevation(lat, lon)
                y = elevation_to_y(elev)
                biome = get_biome(lat, lon, elev)
                
                # Surface block
                if biome in (BIOME_DESERT, BIOME_BADLANDS):
                    surface = "minecraft:sand"
                    sub = "minecraft:sandstone"
                elif biome == BIOME_SNOWY_PEAKS:
                    surface = "minecraft:snow_block"
                    sub = "minecraft:stone"
                elif biome == BIOME_BEACH:
                    surface = "minecraft:sand"
                    sub = "minecraft:sand"
                else:
                    surface = "minecraft:grass_block"
                    sub = "minecraft:dirt"
                
                # Fill layers
                current_cmds.append(f"fill {start_x} 0 {start_z} {end_x} 0 {end_z} minecraft:bedrock")
                current_cmds.append(f"fill {start_x} 1 {start_z} {end_x} {max(1, y-5)} {end_z} minecraft:stone")
                if y > 2:
                    current_cmds.append(f"fill {start_x} {max(2, y-4)} {start_z} {end_x} {y-1} {end_z} {sub}")
                current_cmds.append(f"fill {start_x} {y} {start_z} {end_x} {y} {end_z} {surface}")
                
                # Water in low areas
                if y < WATER_LEVEL:
                    current_cmds.append(f"fill {start_x} {y+1} {start_z} {end_x} {WATER_LEVEL-1} {end_z} minecraft:water")
                
                cmd_count += 5
            
            # Split into files of 10000 commands max
            if len(current_cmds) >= 10000:
                functions.append(current_cmds)
                current_cmds = []
                func_idx += 1
    
    if current_cmds:
        functions.append(current_cmds)
    
    print(f"Generated {cmd_count} commands in {len(functions)} function files")
    return functions


def write_datapack(functions, output_dir):
    """Write terrain generation as a datapack with functions."""
    
    dp_dir = os.path.join(output_dir, "datapacks", "isracraft_terrain")
    func_dir = os.path.join(dp_dir, "data", "isracraft", "function")
    os.makedirs(func_dir, exist_ok=True)
    
    # pack.mcmeta
    with open(os.path.join(dp_dir, "pack.mcmeta"), "w") as f:
        json.dump({"pack": {"pack_format": 61, "description": "IsraCraft terrain generator"}}, f)
    
    # Main function that calls all sub-functions
    main_cmds = []
    for i, func_cmds in enumerate(functions):
        fname = f"terrain_{i:04d}"
        filepath = os.path.join(func_dir, f"{fname}.mcfunction")
        with open(filepath, "w") as f:
            f.write("\n".join(func_cmds))
        main_cmds.append(f"function isracraft:{fname}")
        print(f"  Written {fname}.mcfunction ({len(func_cmds)} commands)")
    
    # Master function
    with open(os.path.join(func_dir, "generate_all.mcfunction"), "w") as f:
        f.write("# IsraCraft Terrain Generator\n")
        f.write("# Run: /function isracraft:generate_all\n")
        f.write(f"# Total functions: {len(functions)}\n")
        f.write("say [IsraCraft] Starting terrain generation...\n")
        f.write("\n".join(main_cmds))
        f.write("\nsay [IsraCraft] Terrain generation complete!")
    
    # Also write a sequential runner (for large worlds, run one at a time)
    with open(os.path.join(func_dir, "generate_step.mcfunction"), "w") as f:
        f.write("# Run terrain functions one by one to avoid lag\n")
        f.write("# Usage: /function isracraft:generate_step\n")
        for i in range(len(functions)):
            f.write(f"# Step {i}: /function isracraft:terrain_{i:04d}\n")
    
    print(f"\nDatapack written to: {dp_dir}")
    print(f"To generate terrain, run in-game: /function isracraft:generate_all")
    print(f"Or run step by step: /function isracraft:terrain_0000 etc.")
    return dp_dir


if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "/opt/minecraft/israel"
    
    print("=" * 60)
    print("IsraCraft Terrain Generator")
    print("=" * 60)
    print(f"Scale: 1:{SCALE}")
    print(f"Map dimensions: {WIDTH_BLOCKS} x {HEIGHT_BLOCKS} blocks")
    print(f"Output: {output}")
    print()
    
    # Test some points
    print("Elevation test points:")
    test_points = [
        ("Jerusalem", 31.77, 35.23),
        ("Tel Aviv", 32.08, 34.77),
        ("Dead Sea", 31.50, 35.47),
        ("Hermon", 33.30, 35.77),
        ("Eilat", 29.55, 34.95),
        ("Haifa", 32.82, 34.96),
    ]
    for name, lat, lon in test_points:
        elev = get_elevation(lat, lon)
        y = elevation_to_y(elev)
        x, z = lat_lon_to_blocks(lat, lon)
        biome = get_biome(lat, lon, elev)
        print(f"  {name:12s}: elev={elev:7.0f}m -> Y={y:3d} | blocks=({x:4d}, {z:4d}) | biome={biome}")
    
    print()
    functions = generate_mcfunction()
    dp_path = write_datapack(functions, output)
    
    print()
    print("=" * 60)
    print("DONE!")
    print("=" * 60)
