import os

# Fix BlueMap core.conf - accept download
core = "/opt/minecraft/plugins/BlueMap/core.conf"
if os.path.exists(core):
    with open(core) as f:
        data = f.read()
    data = data.replace("accept-download: false", "accept-download: true")
    with open(core, "w") as f:
        f.write(data)
    print("core.conf: accept-download set to true")

# Fix BlueMap webserver.conf - port 8123
ws = "/opt/minecraft/plugins/BlueMap/webserver.conf"
if os.path.exists(ws):
    with open(ws) as f:
        data = f.read()
    data = data.replace("port: 8100", "port: 8123")
    with open(ws, "w") as f:
        f.write(data)
    print("webserver.conf: port set to 8123")
else:
    print("webserver.conf not found yet (first run?)")
