# IsraCraft - Free Hosting Options

## Option 1: Self-Host (Your PC) - FREE
- Run server/start.bat on your computer
- Port forward 25565 on your router
- Players connect via your public IP
- Pros: Full control, no limits
- Cons: Must keep PC on, uses your bandwidth

## Option 2: Oracle Cloud Free Tier - FREE FOREVER
Best free option for 24/7 servers!

1. Sign up: https://cloud.oracle.com/
2. Create ARM instance (free tier):
   - Shape: VM.Standard.A1.Flex
   - 4 OCPUs, 24GB RAM (free!)
   - 200GB storage (free!)
3. Install Ubuntu, then:
```bash
sudo apt update && sudo apt install openjdk-21-jre-headless screen
mkdir minecraft && cd minecraft
# Upload your server files
screen -S minecraft
java -Xms4G -Xmx8G -jar paper.jar --nogui
# Ctrl+A, D to detach
```

## Option 3: Google Cloud Free Tier - FREE (limited)
- e2-micro instance (free tier)
- Only 1GB RAM - tight for Minecraft
- Better for small groups (2-3 players)

## Option 4: Aternos - FREE (with limitations)
- https://aternos.org/
- Free Minecraft hosting
- Server sleeps when no players online
- Limited plugin support
- Queue wait times during peak hours

## Option 5: Minehut - FREE (with limitations)  
- https://minehut.com/
- Free plan: 1GB RAM, 10 player slots
- Always online option costs money
- Plugin support included

## Recommendation
**For serious server: Oracle Cloud Free Tier**
- 24/7 uptime, plenty of RAM, real Linux server
- Supports all plugins, custom map, unlimited players
- Truly free, no credit card charges

**For testing/small group: Self-host or Aternos**
