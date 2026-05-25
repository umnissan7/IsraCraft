"""
IsraCraft Terrain Builder - Uses forceload + fill commands via RCON.
Generates Israel terrain in batches: forceload area -> fill -> unforceload.
"""
import socket
import struct
import math
import time
import sys

HOST = '172.17.0.2'
PORT = 25575
PASSWORD = 'IsraCraft2026!'

# ============== CONFIG ==============
SCALE = 100
SEA_LEVEL = 63

# Israel bounding box
LAT_NORTH = 33.35
LAT_SOUTH = 29.49
LON_WEST = 34.20
LON_EAST = 35.90

WIDTH_BLOCKS = int((LON_EAST - LON_WEST) * 111000 / SCALE)   # ~1886
HEIGHT_BLOCKS = int((LAT_NORTH - LAT_SOUTH) * 111000 / SCALE) # ~4286

# Batch size (forceload area)
BATCH = 128  # 128x128 blocks per batch = 8x8 chunks

# ============== ELEVATION MODEL ==============
ELEVATION_POINTS = [
    (33.30, 35.77, 2236), (32.90, 35.75, 900), (33.00, 35.80, 1000),
    (32.95, 35.50, 600), (32.80, 35.40, 500), (32.99, 35.40, 1208),
    (32.82, 35.58, -212), (32.75, 35.00, 400), (32.80, 34.98, 300),
    (32.00, 34.78, 20), (31.50, 34.50, 30), (31.00, 34.60, 40),
    (32.08, 34.77, 10), (31.77, 35.23, 800), (31.75, 35.20, 750),
    (31.78, 35.25, 826), (31.50, 35.47, -430), (31.30, 35.45, -420),
    (31.70, 35.48, -400), (31.40, 35.30, 200), (31.60, 35.35, 300),
    (31.32, 35.35, 60), (30.85, 34.80, 500), (30.60, 34.90, 600),
    (30.60, 34.80, 200), (30.63, 34.75, 600), (30.57, 34.85, 600),
    (30.00, 35.10, 100), (29.80, 35.00, 50), (29.55, 34.95, 10),
    (32.50, 34.40, -30), (31.50, 34.30, -30), (30.50, 34.20, -30),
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
        return -30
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
    if elevation_meters < 0:
        y = 20 + (elevation_meters + 430) / 430 * 43
    else:
        y = 63 + (elevation_meters / 2236) * 117
    return max(1, min(250, int(y)))


def get_surface_block(lat, lon, elev):
    if lat < 31.0:
        return "sand"
    if lat < 31.5 and lon > 35.3:
        return "sand"
    if elev > 1800:
        return "snow_block"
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
    if 30.5 < lat < 30.7 and 34.7 < lon < 34.9:
        return "terracotta"
    if lat < 31.3:
        return "sand"
    return "grass_block"


def get_sub_block(surface):
    if surface in ("sand", "terracotta"):
        return "sandstone"
    if surface == "snow_block":
        return "stone"
    return "dirt"


# ============== RCON ==============
class RCONClient:
    def __init__(self):
        self.sock = None
        self.connect()
    
    def connect(self):
        if self.sock:
            try:
                self.sock.close()
            except:
                pass
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.settimeout(60)
        self.sock.connect((HOST, PORT))
        # Auth
        pkt = struct.pack('<ii', 1, 3) + PASSWORD.encode('utf-8') + b'\x00\x00'
        self.sock.send(struct.pack('<i', len(pkt)) + pkt)
        self.sock.recv(4096)
    
    def send(self, command):
        try:
            pkt = struct.pack('<ii', 2, 2) + command.encode('utf-8') + b'\x00\x00'
            self.sock.send(struct.pack('<i', len(pkt)) + pkt)
            resp = self.sock.recv(4096)
            return resp[12:-2].decode('utf-8', errors='replace')
        except (ConnectionResetError, BrokenPipeError, socket.timeout):
            self.connect()
            pkt = struct.pack('<ii', 2, 2) + command.encode('utf-8') + b'\x00\x00'
            self.sock.send(struct.pack('<i', len(pkt)) + pkt)
            resp = self.sock.recv(4096)
            return resp[12:-2].decode('utf-8', errors='replace')
    
    def close(self):
        self.sock.close()


def build_terrain():
    """Build terrain using forceload + fill in batches."""
    
    rcon = RCONClient()
    print(f"Connected to RCON")
    print(f"Map: {WIDTH_BLOCKS}x{HEIGHT_BLOCKS} blocks, batch={BATCH}")
    
    total_batches_x = math.ceil(WIDTH_BLOCKS / BATCH)
    total_batches_z = math.ceil(HEIGHT_BLOCKS / BATCH)
    total_batches = total_batches_x * total_batches_z
    
    print(f"Total batches: {total_batches_x} x {total_batches_z} = {total_batches}")
    
    # Disable autosave during generation
    rcon.send("save-off")
    
    completed = 0
    start_time = time.time()
    fills_sent = 0
    
    for bz in range(total_batches_z):
        for bx in range(total_batches_x):
            x1 = bx * BATCH
            z1 = bz * BATCH
            x2 = min(x1 + BATCH - 1, WIDTH_BLOCKS - 1)
            z2 = min(z1 + BATCH - 1, HEIGHT_BLOCKS - 1)
            
            # Forceload this area
            rcon.send(f"forceload add {x1} {z1} {x2} {z2}")
            time.sleep(0.1)  # Let chunks generate
            
            # Sample center of batch for terrain type
            mid_x = (x1 + x2) // 2
            mid_z = (z1 + z2) // 2
            lat, lon = blocks_to_lat_lon(mid_x, mid_z)
            land = is_land(lat, lon)
            
            if land:
                elev = get_elevation(lat, lon)
                terrain_y = elevation_to_y(elev)
                surface = get_surface_block(lat, lon, elev)
                sub = get_sub_block(surface)
                
                # Bedrock
                rcon.send(f"fill {x1} -64 {z1} {x2} -64 {z2} bedrock")
                # Stone
                rcon.send(f"fill {x1} -63 {z1} {x2} {max(-63, terrain_y - 5)} {z2} stone")
                # Sub layer
                if terrain_y - 4 > -63:
                    rcon.send(f"fill {x1} {max(-63, terrain_y - 4)} {z1} {x2} {terrain_y - 1} {z2} {sub}")
                # Surface
                rcon.send(f"fill {x1} {terrain_y} {z1} {x2} {terrain_y} {z2} {surface}")
                # Water in low areas 
                if terrain_y < SEA_LEVEL:
                    rcon.send(f"fill {x1} {terrain_y + 1} {z1} {x2} {SEA_LEVEL - 1} {z2} water")
                fills_sent += 5
            else:
                # Ocean
                rcon.send(f"fill {x1} -64 {z1} {x2} -64 {z2} bedrock")
                rcon.send(f"fill {x1} -63 {z1} {x2} -55 {z2} stone")
                rcon.send(f"fill {x1} -54 {z1} {x2} -50 {z2} gravel")
                rcon.send(f"fill {x1} -49 {z1} {x2} {SEA_LEVEL - 1} {z2} water")
                fills_sent += 4
            
            # Unforceload
            rcon.send(f"forceload remove {x1} {z1} {x2} {z2}")
            
            completed += 1
            
            # Progress update every 10 batches
            if completed % 10 == 0:
                elapsed = time.time() - start_time
                rate = completed / elapsed
                eta = (total_batches - completed) / rate if rate > 0 else 0
                print(f"  [{completed}/{total_batches}] {fills_sent} fills, "
                      f"{elapsed:.0f}s elapsed, ETA {eta:.0f}s")
    
    # Re-enable autosave
    rcon.send("save-on")
    rcon.send("save-all")
    
    elapsed = time.time() - start_time
    print(f"\nDone! {completed} batches, {fills_sent} fills in {elapsed:.0f}s")
    rcon.close()


if __name__ == "__main__":
    print("=" * 60)
    print("IsraCraft Terrain Builder (forceload + fill)")
    print("=" * 60)
    
    # Quick test
    tests = [
        ("Jerusalem", 31.77, 35.23),
        ("Tel Aviv", 32.08, 34.77),
        ("Dead Sea", 31.50, 35.47),
        ("Hermon", 33.30, 35.77),
    ]
    for name, lat, lon in tests:
        elev = get_elevation(lat, lon)
        y = elevation_to_y(elev)
        land = is_land(lat, lon)
        print(f"  {name:12s}: elev={elev:6.0f}m Y={y:3d} land={land}")
    print()
    
    build_terrain()
