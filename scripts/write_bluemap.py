def marker(x, y, z, label, detail):
    return f'''      {{
        type: "poi"
        position: {{ x: {x}, y: {y}, z: {z} }}
        label: "{label}"
        detail: "{detail}"
      }}'''

markers = "\n".join([
    f"      spawn:\n{marker(100,65,100,'Ben Gurion Airport','Arrival spawn - speak to Tour Guide Yael')}",
    f"      jerusalem:\n{marker(500,72,-200,'Jerusalem','The Eternal City - 3000 years of history')}",
    f"      telaviv:\n{marker(-100,64,0,'Tel Aviv','The White City - Bauhaus architecture and Jaffa port')}",
    f"      masada:\n{marker(850,95,-150,'Masada','Last stand of 960 Jewish zealots in 73 CE')}",
    f"      deadsea:\n{marker(800,28,-100,'Dead Sea','430m below sea level - Qumran caves nearby')}",
    f"      eilat:\n{marker(200,64,-820,'Eilat - Red Sea','Coral reef and Solomons mines')}",
    f"      haifa:\n{marker(350,64,350,'Haifa','Bahai Gardens cascading down Mount Carmel')}",
    f"      galilee:\n{marker(450,64,420,'Sea of Galilee','Ancient caves, fishing village, sea grottoes')}",
    f"      golan:\n{marker(480,80,560,'Golan Heights','1967 bunkers, ancient Gamla, Mount Hermon')}",
    f"      negev:\n{marker(300,65,-450,'Negev Desert','Nabatean ruins, Ben-Gurion kibbutz, water carrier')}",
    f"      makhtesh:\n{marker(250,55,-640,'Makhtesh Ramon','Worlds largest erosion crater')}",
    f"      akko:\n{marker(370,64,380,'Akko (Acre)','Underground Crusader city and Templar tunnels')}",
])

conf = f"""world: "israel/dimensions/minecraft/overworld"
dimension: "minecraft:overworld"
name: "IsraCraft - Land of Israel"
sorting: 0
start-pos: {{ x: 400, z: -200 }}
sky-color: "#7dabff"
void-color: "#000000"
sky-light: 1
ambient-light: 0.1
remove-caves-below-y: 55
cave-detection-ocean-floor: 10000
min-inhabited-time: 0
render-edges: true
enable-perspective-view: true
enable-flat-view: true
enable-free-flight-view: true
enable-hires: true
storage: "file"
ignore-missing-light-data: true
marker-sets: {{
  locations: {{
    label: "Key Locations"
    toggleable: true
    default-hidden: false
    markers: {{
{markers}
    }}
  }}
}}
"""
open('/opt/minecraft/plugins/BlueMap/maps/israel.conf', 'w').write(conf)
print('BlueMap israel.conf written successfully')
