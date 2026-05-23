import subprocess

key = r'C:\Users\meirh\.ssh\isracraft_key'
ip = '82.70.217.224'

def ssh(cmd):
    r = subprocess.run(['ssh', '-i', key, '-o', 'StrictHostKeyChecking=no', f'ubuntu@{ip}', cmd],
        capture_output=True, text=True, timeout=30)
    return (r.stdout + r.stderr).strip()

import sys
username = sys.argv[1] if len(sys.argv) > 1 else None

print("Installing mcrcon...")
print(ssh('pip3 install mcrcon 2>&1 | tail -1'))

rcon_script = (
    'python3 -c "'
    'from mcrcon import MCRcon;'
    'r=MCRcon(chr(49)+chr(50)+chr(55)+chr(46)+chr(48)+chr(46)+chr(48)+chr(46)+chr(49),chr(73)+chr(115)+chr(114)+chr(97)+chr(67)+chr(114)+chr(97)+chr(102)+chr(116)+chr(50)+chr(48)+chr(50)+chr(54)+chr(33),25575);'
    'r.connect();'
    'print(r.command(chr(108)+chr(105)+chr(115)+chr(116)));'
    'r.disconnect()"'
)
# Simpler: write a temp script on the server
ssh('cat > /tmp/rcon_test.py << \'PYEOF\'\nfrom mcrcon import MCRcon\nr = MCRcon("127.0.0.1", "IsraCraft2026!", 25575)\nr.connect()\nprint("Players:", r.command("list"))\nr.disconnect()\nPYEOF')
print("Testing RCON list...")
print(ssh('python3 /tmp/rcon_test.py 2>&1'))

if username:
    ssh(f'cat > /tmp/rcon_op.py << \'PYEOF\'\nfrom mcrcon import MCRcon\nr = MCRcon("127.0.0.1", "IsraCraft2026!", 25575)\nr.connect()\nprint(r.command("op {username}"))\nr.disconnect()\nPYEOF')
    print(f"Opping {username}...")
    print(ssh('python3 /tmp/rcon_op.py 2>&1'))
    print(f"{username} is now OP!")
