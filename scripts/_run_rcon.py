"""Update RCON script IP then run commands."""
import sys, os

# Read the RCON script
with open("/tmp/_rcon_run.py") as f:
    data = f.read()

# Replace IP with new container IP
data = data.replace("127.0.0.1", "172.17.0.2")
with open("/tmp/_rcon_run3.py", "w") as f:
    f.write(data)

print("Updated RCON script to use 172.17.0.2")

# Now exec it with the provided args
os.execv(sys.executable, [sys.executable, "/tmp/_rcon_run3.py"] + sys.argv[1:])
