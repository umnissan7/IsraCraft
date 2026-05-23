#!/bin/bash
# IsraCraft - Oracle Cloud Free Tier Deployment Script
# Run this on your Oracle Cloud VM after SSH-ing in
# VM specs (Always Free): 4 ARM CPUs, 24GB RAM - more than enough for MC

set -e

echo "=== IsraCraft Cloud Deployment ==="

# Install Docker
if ! command -v docker &> /dev/null; then
    echo "[1/4] Installing Docker..."
    sudo apt-get update
    sudo apt-get install -y ca-certificates curl gnupg
    sudo install -m 0755 -d /etc/apt/keyrings
    curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
    sudo chmod a+r /etc/apt/keyrings/docker.gpg
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
    sudo apt-get update
    sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
    sudo usermod -aG docker $USER
    echo "Docker installed. You may need to re-login for group changes."
fi

# Clone the repo
echo "[2/4] Cloning IsraCraft..."
if [ ! -d "IsraCraft" ]; then
    git clone https://github.com/umnissan7/IsraCraft.git
fi
cd IsraCraft

# Build and start
echo "[3/4] Building and starting server..."
sudo docker compose up -d --build

# Open firewall
echo "[4/4] Opening firewall ports..."
sudo iptables -I INPUT -p tcp --dport 25565 -j ACCEPT
sudo iptables -I INPUT -p tcp --dport 8123 -j ACCEPT
sudo netfilter-persistent save 2>/dev/null || true

# Get public IP
PUBLIC_IP=$(curl -s ifconfig.me)

echo ""
echo "============================================"
echo "  IsraCraft is LIVE!"
echo "============================================"
echo "  Minecraft: ${PUBLIC_IP}:25565"
echo "  Dynmap:    http://${PUBLIC_IP}:8123"
echo "============================================"
echo ""
echo "Add this to Minecraft → Multiplayer → Add Server"
echo "Server Address: ${PUBLIC_IP}"
echo ""
echo "To view logs:  sudo docker logs -f isracraft"
echo "To stop:       sudo docker compose down"
echo "To restart:    sudo docker compose restart"
