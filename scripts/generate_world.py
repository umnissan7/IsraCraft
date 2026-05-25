"""
IsraCraft Direct World Generator
Writes .mca region files directly using anvil-parser.
Generates Israel terrain from elevation model at 1:100 scale.
"""
import anvil
import math
import os
import sys
import time

# ============== CONFIG ==============
SCALE = 100
SEA_LEVEL = 63
WATER_LEVEL = 63

# Israel bounding box
LAT_NORTH = 33.35
LAT_SOUTH = 29.49
LON_WEST = 34.20
LON_EAST = 35.90

# Dimensions in blocks
WIDTH_BLOCKS = int((LON_EAST - LON_WEST) * 111000 / SCALE)   # ~1886
HEIGHT_BLOCKS = int((LAT_NORTH - LAT_SOUTH) * 111000 / SCALE) # ~4286

# ============== ELEVATION MODEL ==============
ELEVATION_POINTS = [
    (33.30, 35.77, 2236),  # Hermon
    (32.90, 35.75, 900), (33.00, 35.80, 1000),  # Golan
    (32.95, 35.50, 600), (32.80, 35.40, 500),  # Galilee
    (32.99, 35.40, 1208),  # Meron
    (32.82, 35.58, -212),  # Kinneret
    (32.75, 35.00, 400), (32.80, 34.98, 300),  # Carmel
    (32.00, 34.78, 20), (31.50, 34.50, 30), (31.00, 34.60, 40),  # Coast
    (32.08, 34.77, 10),  # Tel Aviv
    (31.77, 35.23, 800), (31.75, 35.20, 750),  # Jerusalem
    (31.78, 35.25, 826),  # Mt of Olives
    (31.50, 35.47, -430), (31.30, 35.45, -420), (31.70, 35.48, -400),  # Dead Sea
    (31.40, 35.30, 200), (31.60, 35.35, 300),  # Judean Desert
    (31.32, 35.35, 60),  # Masada
    (30.85, 34.80, 500), (30.60, 34.90, 600),  # Negev
    (30.60, 34.80, 200), (30.63, 34.75, 600), (30.57, 34.85, 600),  # Ramon
    (30.00, 35.10, 100), (29.80, 35.00, 50),  # Arava
    (29.55, 34.95, 10),  # Eilat
    (32.50, 34.40, -30), (31.50, 34.30, -30), (30.50, 34.20, -30),  # Sea
]

COASTLINE = [
    (33.05, 35.10), (32.82, 34.96), (32.50, 34.88), (32.08, 34.77),
    (31.80, 34.65), (31.60, 34.56), (31.33, 34.35), (31.20, 34.28),
    (30.50, 34.30), (29.50, 34.90),
]


def blocks_to_lat_lon(x, z):
    lon = LON_WEST + (x / WIDTH_BLOCKS) * (LON_EAST - LON_WEST)
    lat = LAT_NORTH - (z / HEIGHT_BLOCKS) * (LAT_NORTH - LAT_SOUTH)
    return lat, lon


def is_land(lat, lon):
    if lon > 35.90 or lat < 29.5 or lat > 33.35:
        return False
    if lat < 30.5 and lon < 34.50:
        return False
    for i in range(len(COASTLINE) - 1):
        lat1, lon1 = COASTLINE[i]
        lat2, lon2 = COASTLINE[i + 1]
        if lat2 <= lat <= lat1:
            t = (lat - lat2) / (lat1 - lat2) if lat1 != lat2 else 0
            coast_lon = lon2 + t * (lon1 - lon2)
            if lon < coast_lon:
                return False
            break
    return True


def get_elevation(lat, lon):
    if not is_land(lat, lon):
        return -30  # sea floor
    total_weight = 0
    weighted_elev = 0
    for plat, plon, pelev in ELEVATION_POINTS:
        dist = math.sqrt((lat - plat)**2 + (lon - plon)**2)
        if dist < 0.001:
            return pelev
        weight = 1.0 / (dist ** 2.5)
        weighted_elev += weight * pelev
        total_weight += weight
    return weighted_elev / total_weight if total_weight > 0 else 0


def elevation_to_y(elevation_meters):
    # Map to 0-255 range (old format for anvil-parser compatibility)
    # -430m (Dead Sea) -> Y=20, 0m (sea level) -> Y=63, 2236m (Hermon) -> Y=180
    if elevation_meters < 0:
        y = 20 + (elevation_meters + 430) / 430 * 43
    else:
        y = 63 + (elevation_meters / 2236) * 117
    return max(1, min(250, int(y)))


def get_surface_block(lat, lon, elev):
    """Get the surface block type based on location."""
    # Desert: south of 31N or in Arava
    if lat < 31.0:
        return "sand"
    if lat < 31.5 and lon > 35.3:
        return "sand"
    # Snow: Hermon
    if elev > 1800:
        return "snow_block"
    # Beach
    if elev < 15 and elev >= 0:
        for i in range(len(COASTLINE) - 1):
            lat1, lon1 = COASTLINE[i]
            lat2, lon2 = COASTLINE[i + 1]
            if lat2 <= lat <= lat1:
                t = (lat - lat2) / (lat1 - lat2) if lat1 != lat2 else 0
                coast_lon = lon2 + t * (lon1 - lon2)
                if lon - coast_lon < 0.03:
                    return "sand"
                break
    # Rocky areas: Dead Sea cliffs, Makhtesh
    if 30.5 < lat < 30.7 and 34.7 < lon < 34.9:
        return "terracotta"  # Makhtesh Ramon
    # Forest (Galilee, Jerusalem hills, Carmel)
    if lat > 32.5 and elev > 200:
        return "grass_block"
    if 31.5 < lat < 32.2 and 35.0 < lon < 35.35 and elev > 400:
        return "grass_block"
    # Default
    if lat < 31.3:
        return "sand"
    return "grass_block"


def get_sub_block(surface):
    """Get the block below surface."""
    if surface == "sand":
        return "sandstone"
    if surface == "terracotta":
        return "stone"
    if surface == "snow_block":
        return "stone"
    return "dirt"


# Pre-create block objects for performance
BLOCKS = {}
def get_block(name):
    if name not in BLOCKS:
        BLOCKS[name] = anvil.Block("minecraft", name)
    return BLOCKS[name]


def generate_world(output_dir):
    """Generate the full Israel terrain as .mca region files."""
    
    region_dir = os.path.join(output_dir, "region")
    os.makedirs(region_dir, exist_ok=True)
    
    # Calculate region bounds
    min_rx = 0
    max_rx = WIDTH_BLOCKS // 512 + 1
    min_rz = 0
    max_rz = HEIGHT_BLOCKS // 512 + 1
    
    total_regions = (max_rx - min_rx) * (max_rz - min_rz)
    print(f"Generating {total_regions} region files...")
    print(f"Region X: {min_rx} to {max_rx-1}, Region Z: {min_rz} to {max_rz-1}")
    
    region_count = 0
    total_chunks = 0
    
    for rx in range(min_rx, max_rx):
        for rz in range(min_rz, max_rz):
            region_count += 1
            start_time = time.time()
            
            region = anvil.EmptyRegion(rx, rz)
            chunks_in_region = 0
            
            for cx in range(32):  # 32 chunks per region
                for cz in range(32):
                    chunk_x = rx * 32 + cx
                    chunk_z = rz * 32 + cz
                    
                    # Check if this chunk is within our map bounds
                    block_x = chunk_x * 16
                    block_z = chunk_z * 16
                    
                    if block_x >= WIDTH_BLOCKS + 16 or block_z >= HEIGHT_BLOCKS + 16:
                        continue
                    
                    # Generate chunk terrain
                    chunk = anvil.EmptyChunk(chunk_x, chunk_z)
                    has_content = False
                    
                    for local_x in range(16):
                        for local_z in range(16):
                            wx = block_x + local_x
                            wz = block_z + local_z
                            
                            if wx >= WIDTH_BLOCKS or wz >= HEIGHT_BLOCKS:
                                continue
                            
                            lat, lon = blocks_to_lat_lon(wx, wz)
                            land = is_land(lat, lon)
                            
                            if land:
                                elev = get_elevation(lat, lon)
                                terrain_y = elevation_to_y(elev)
                                surface = get_surface_block(lat, lon, elev)
                                sub = get_sub_block(surface)
                                
                                # Bedrock
                                chunk.set_block(get_block("bedrock"), local_x, 0, local_z)
                                
                                # Stone layer
                                for y in range(1, max(1, terrain_y - 4)):
                                    chunk.set_block(get_block("stone"), local_x, y, local_z)
                                
                                # Sub-surface
                                for y in range(max(1, terrain_y - 4), terrain_y):
                                    chunk.set_block(get_block(sub), local_x, y, local_z)
                                
                                # Surface
                                chunk.set_block(get_block(surface), local_x, terrain_y, local_z)
                                
                                # Fill water in low areas
                                if terrain_y < WATER_LEVEL:
                                    for y in range(terrain_y + 1, WATER_LEVEL):
                                        chunk.set_block(get_block("water"), local_x, y, local_z)
                                
                                has_content = True
                            else:
                                # Ocean
                                chunk.set_block(get_block("bedrock"), local_x, 0, local_z)
                                for y in range(1, 10):
                                    chunk.set_block(get_block("stone"), local_x, y, local_z)
                                for y in range(10, 15):
                                    chunk.set_block(get_block("gravel"), local_x, y, local_z)
                                for y in range(15, WATER_LEVEL):
                                    chunk.set_block(get_block("water"), local_x, y, local_z)
                                has_content = True
                    
                    if has_content:
                        region.add_chunk(chunk)
                        chunks_in_region += 1
            
            if chunks_in_region > 0:
                # Save region file
                region_file = os.path.join(region_dir, f"r.{rx}.{rz}.mca")
                region.save(region_file)
                elapsed = time.time() - start_time
                total_chunks += chunks_in_region
                print(f"  [{region_count}/{total_regions}] r.{rx}.{rz}.mca: {chunks_in_region} chunks ({elapsed:.1f}s)")
            else:
                print(f"  [{region_count}/{total_regions}] r.{rx}.{rz}.mca: SKIPPED (empty)")
    
    print(f"\nDone! Generated {total_chunks} chunks in {region_count} regions")
    return total_chunks


if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "/opt/minecraft/israel/dimensions/minecraft/overworld"
    
    print("=" * 60)
    print("IsraCraft Direct World Generator")
    print("=" * 60)
    print(f"Scale: 1:{SCALE}")
    print(f"Map: {WIDTH_BLOCKS} x {HEIGHT_BLOCKS} blocks")
    print(f"Output: {output}")
    print()
    
    # Test elevation
    tests = [
        ("Jerusalem", 31.77, 35.23),
        ("Tel Aviv", 32.08, 34.77),
        ("Dead Sea", 31.50, 35.47),
        ("Hermon", 33.30, 35.77),
        ("Eilat", 29.55, 34.95),
        ("Haifa", 32.82, 34.96),
    ]
    print("Elevation checks:")
    for name, lat, lon in tests:
        elev = get_elevation(lat, lon)
        y = elevation_to_y(elev)
        print(f"  {name:12s}: {elev:7.0f}m -> Y={y}")
    print()
    
    generate_world(output)
