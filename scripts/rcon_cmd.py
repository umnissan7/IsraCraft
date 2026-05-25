"""Send arbitrary RCON command to IsraCraft server."""
import socket
import struct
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

if __name__ == '__main__':
    cmd = ' '.join(sys.argv[1:])
    if not cmd:
        print("Usage: python3 rcon_cmd.py <command>")
        sys.exit(1)
    print(send_rcon(cmd))
