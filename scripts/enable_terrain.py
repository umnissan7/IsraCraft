"""Enable isracraft_terrain datapack and run terrain generation."""
import socket
import struct
import time
import sys

HOST = '172.17.0.2'
PORT = 25575
PASSWORD = 'IsraCraft2026!'

def send_rcon(command):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(30)
    sock.connect((HOST, PORT))
    
    # Authenticate
    pkt = struct.pack('<ii', 1, 3) + PASSWORD.encode('utf-8') + b'\x00\x00'
    sock.send(struct.pack('<i', len(pkt)) + pkt)
    resp = sock.recv(4096)
    
    # Send command
    pkt = struct.pack('<ii', 2, 2) + command.encode('utf-8') + b'\x00\x00'
    sock.send(struct.pack('<i', len(pkt)) + pkt)
    resp = sock.recv(4096)
    
    result = resp[12:-2].decode('utf-8', errors='replace')
    sock.close()
    return result

# Enable datapack
print("Enabling datapack...")
result = send_rcon('datapack enable "file/isracraft_terrain"')
print(f"  {result}")

time.sleep(2)

# Check it's enabled
print("Checking datapacks...")
result = send_rcon('datapack list')
print(f"  {result}")

# Run terrain generation step by step
if '--generate' in sys.argv:
    print("\nStarting terrain generation...")
    for i in range(3):
        print(f"  Running terrain_{i:04d}...")
        result = send_rcon(f'function isracraft:terrain_{i:04d}')
        print(f"    {result}")
        time.sleep(5)  # Give server time to process
    print("Done!")
