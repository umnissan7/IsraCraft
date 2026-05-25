"""Minimal RCON client using only Python stdlib."""
import socket, struct, sys

def rcon_send(sock, req_id, req_type, payload):
    data = payload.encode('utf-8') + b'\x00\x00'
    pkt = struct.pack('<iii', 4 + 4 + len(data), req_id, req_type) + data
    sock.sendall(pkt)

def rcon_recv(sock):
    def read_exactly(n):
        buf = b''
        while len(buf) < n:
            chunk = sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionError('RCON connection closed')
            buf += chunk
        return buf
    length = struct.unpack('<i', read_exactly(4))[0]
    body = read_exactly(length)
    req_id, resp_type = struct.unpack('<ii', body[:8])
    payload = body[8:-2].decode('utf-8')
    return req_id, resp_type, payload

host, port, password = '127.0.0.1', 25575, 'IsraCraft2026!'
commands = sys.argv[1:]

sock = socket.create_connection((host, port), timeout=10)
rcon_send(sock, 1, 3, password)  # auth
rid, rt, _ = rcon_recv(sock)
if rid == -1:
    print('AUTH FAILED'); sys.exit(1)
print('RCON authenticated')
for i, cmd in enumerate(commands):
    rcon_send(sock, i + 10, 2, cmd)
    rid, rt, resp = rcon_recv(sock)
    print(f'> {cmd}')
    print(f'  {resp}')
sock.close()
