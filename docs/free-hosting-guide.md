# IsraCraft - Free Cloud Hosting Guide

## RECOMMENDED: Oracle Cloud Free Tier (FREE FOREVER, 24/7)

The best free hosting for Minecraft. You get a VM with **4 CPUs + 24GB RAM** permanently free.

### Step 1: Create Oracle Cloud Account (5 min)
1. Go to https://cloud.oracle.com/
2. Click "Sign Up" → use your email
3. Credit card required for verification (you will NOT be charged)
4. Select your home region (closest to Israel: Frankfurt or Zurich)

### Step 2: Create a Free VM (3 min)
1. Go to **Compute → Instances → Create Instance**
2. Name: `isracraft`
3. Image: **Ubuntu 22.04** (Canonical)
4. Shape: Click **Change Shape** → **Ampere (ARM)** → **VM.Standard.A1.Flex**
   - OCPUs: **4** (free up to 4)
   - Memory: **24 GB** (free up to 24)
5. Add SSH key (download or paste your public key)
6. Click **Create** — wait ~2 minutes

### Step 3: Open Firewall Ports in Oracle Console
1. Go to **Networking → Virtual Cloud Networks** → click your VCN
2. Click **Security Lists** → **Default Security List**
3. Click **Add Ingress Rules**:
   - Source CIDR: `0.0.0.0/0`
   - Destination Port: `25565` (Minecraft)
   - Click **Add**
4. Add another rule for port `8123` (Dynmap web map)

### Step 4: Deploy IsraCraft (1 command!)
SSH into your VM and run:
```bash
curl -sSL https://raw.githubusercontent.com/umnissan7/IsraCraft/master/deploy.sh | bash
```

Or manually:
```bash
git clone https://github.com/umnissan7/IsraCraft.git
cd IsraCraft
bash deploy.sh
```

The script will install Docker, build the server, and start it. At the end it prints your server address.

### Step 5: Connect!
In Minecraft → Multiplayer → Add Server:
- Server Address: `<your-vm-public-ip>`
- That's it! Share this IP with friends.

---

## Alternative: Aternos (Easiest, but limited)
- https://aternos.org/
- Free, no credit card, instant setup
- Limitations: sleeps when empty, queue times, 4GB RAM max
- Supports Paper + plugins (upload the .jar files)

## Alternative: Self-Host with Tunnel
- Run `server/start.bat` on your PC
- Use playit.gg for free public tunnel (no port forwarding needed)
- Con: Server stops when your PC is off

---

## Server Management (Oracle Cloud)
```bash
# View live logs
sudo docker logs -f isracraft

# Stop server
cd IsraCraft && sudo docker compose down

# Restart server
cd IsraCraft && sudo docker compose restart

# Update server (after git push)
cd IsraCraft && git pull && sudo docker compose up -d --build

# Backup worlds
sudo docker cp isracraft:/opt/minecraft/israel ./backup-$(date +%Y%m%d)
```

**For testing/small group: Self-host or Aternos**
