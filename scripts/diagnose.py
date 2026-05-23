import subprocess, time

key = r'C:\Users\meirh\.ssh\isracraft_key'
ip = '82.70.217.224'

def ssh(cmd):
    r = subprocess.run(['ssh', '-i', key, '-o', 'StrictHostKeyChecking=no', f'ubuntu@{ip}', cmd],
        capture_output=True, text=True, timeout=60)
    return (r.stdout + r.stderr).strip()

print('=== Docker volumes ===')
print(ssh('sudo docker volume ls'))

print('\n=== Container mounts ===')
print(ssh('sudo docker inspect isracraft --format "Mounts: {{len .Mounts}}" 2>/dev/null'))
print(ssh('sudo docker inspect isracraft 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); [print(m[\'Type\'],m[\'Source\'],m[\'Destination\']) for m in d[0][\'Mounts\']]"'))

print('\n=== session.lock files ===')
print(ssh('sudo find /var/lib/docker -name "session.lock" 2>/dev/null | head -10'))

print('\n=== Container status ===')
print(ssh('sudo docker ps -a'))
