# Setup script for IsraCraft Minecraft Server
# All components are FREE

param(
    [string]$ServerDir = ".\server",
    [string]$JavaVersion = "21",
    [string]$PaperVersion = "1.21.4"
)

$ErrorActionPreference = "Stop"

Write-Host "=== IsraCraft Server Setup ===" -ForegroundColor Cyan

# Create directory structure
$dirs = @("server", "server\plugins", "map", "quests", "scripts", "docs", "backups")
foreach ($dir in $dirs) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        Write-Host "Created: $dir" -ForegroundColor Green
    }
}

# Check Java
Write-Host "`nChecking Java..." -ForegroundColor Yellow
try {
    $javaVer = & java -version 2>&1 | Select-Object -First 1
    Write-Host "Found: $javaVer" -ForegroundColor Green
} catch {
    Write-Host "Java not found! Download OpenJDK 21 from: https://adoptium.net/" -ForegroundColor Red
    Write-Host "Install it and re-run this script." -ForegroundColor Red
    exit 1
}

# Download Paper MC
$paperJar = "$ServerDir\paper.jar"
if (-not (Test-Path $paperJar)) {
    Write-Host "`nDownloading Paper MC $PaperVersion..." -ForegroundColor Yellow
    
    # Get latest build number from Paper API
    $buildsUrl = "https://api.papermc.io/v2/projects/paper/versions/$PaperVersion"
    try {
        $buildsResponse = Invoke-RestMethod -Uri $buildsUrl
        $latestBuild = $buildsResponse.builds | Select-Object -Last 1
        
        $downloadUrl = "https://api.papermc.io/v2/projects/paper/versions/$PaperVersion/builds/$latestBuild/downloads/paper-$PaperVersion-$latestBuild.jar"
        Invoke-WebRequest -Uri $downloadUrl -OutFile $paperJar
        Write-Host "Downloaded Paper MC to $paperJar" -ForegroundColor Green
    } catch {
        Write-Host "Failed to download Paper. Get it manually from https://papermc.io/downloads" -ForegroundColor Red
        Write-Host "Place paper.jar in the server/ directory" -ForegroundColor Red
    }
} else {
    Write-Host "Paper MC already exists at $paperJar" -ForegroundColor Green
}

# Create server.properties
$serverProps = @"
# IsraCraft Server Properties
server-port=25565
motd=\u00a7b\u00a7lIsraCraft \u00a7r\u00a77- Explore Israel in Minecraft!
max-players=50
difficulty=normal
gamemode=adventure
level-name=israel
view-distance=12
simulation-distance=8
spawn-protection=0
enable-command-block=true
allow-flight=true
online-mode=true
white-list=false
pvp=true
spawn-npcs=true
generate-structures=false
level-type=flat
"@

$propsFile = "$ServerDir\server.properties"
if (-not (Test-Path $propsFile)) {
    $serverProps | Out-File -FilePath $propsFile -Encoding UTF8
    Write-Host "Created server.properties" -ForegroundColor Green
}

# Create eula.txt (user must agree)
$eulaFile = "$ServerDir\eula.txt"
if (-not (Test-Path $eulaFile)) {
    "# You must accept the Minecraft EULA to run the server`n# https://aka.ms/MinecraftEULA`neula=false" | Out-File -FilePath $eulaFile -Encoding UTF8
    Write-Host "`n[!] IMPORTANT: Edit server/eula.txt and set eula=true to accept Minecraft's EULA" -ForegroundColor Red
}

# Create start script
$startScript = @"
@echo off
title IsraCraft Server
cd /d "%~dp0"
java -Xms2G -Xmx4G -XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 -XX:+UnlockExperimentalVMOptions -XX:+DisableExplicitGC -XX:+AlwaysPreTouch -XX:G1NewSizePercent=30 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=8M -XX:G1ReservePercent=20 -XX:G1HeapWastePercent=5 -XX:G1MixedGCCountTarget=4 -XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90 -XX:G1RSetUpdatingPauseTimePercent=5 -XX:SurvivorRatio=32 -XX:+PerfDisableSharedMem -XX:MaxTenuringThreshold=1 --add-modules=jdk.incubator.vector -jar paper.jar --nogui
pause
"@

$startFile = "$ServerDir\start.bat"
$startScript | Out-File -FilePath $startFile -Encoding ASCII
Write-Host "Created start.bat" -ForegroundColor Green

Write-Host "`n=== Plugin Download Links ===" -ForegroundColor Cyan
Write-Host "Download these FREE plugins and place in server/plugins/:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. BetonQuest (Quests):" -ForegroundColor White
Write-Host "   https://github.com/BetonQuest/BetonQuest/releases" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Citizens (NPCs):" -ForegroundColor White
Write-Host "   https://ci.citizensnpcs.co/job/Citizens2/" -ForegroundColor Gray
Write-Host ""
Write-Host "3. WorldEdit:" -ForegroundColor White
Write-Host "   https://dev.bukkit.org/projects/worldedit/files" -ForegroundColor Gray
Write-Host ""
Write-Host "4. WorldGuard:" -ForegroundColor White
Write-Host "   https://dev.bukkit.org/projects/worldguard/files" -ForegroundColor Gray
Write-Host ""
Write-Host "5. EssentialsX:" -ForegroundColor White
Write-Host "   https://essentialsx.net/downloads.html" -ForegroundColor Gray
Write-Host ""
Write-Host "6. Dynmap (Live web map):" -ForegroundColor White
Write-Host "   https://github.com/webbukkit/dynmap/releases" -ForegroundColor Gray
Write-Host ""
Write-Host "7. Multiverse-Core:" -ForegroundColor White
Write-Host "   https://dev.bukkit.org/projects/multiverse-core/files" -ForegroundColor Gray

Write-Host "`n=== Map Creation ===" -ForegroundColor Cyan
Write-Host "1. Download WorldPainter: https://www.worldpainter.net/" -ForegroundColor Yellow
Write-Host "2. Get Israel heightmap from: https://terrain.party/" -ForegroundColor Yellow
Write-Host "   (Search for 'Israel' and download the heightmap)" -ForegroundColor Gray
Write-Host "3. Import into WorldPainter, apply biomes, export as world" -ForegroundColor Yellow
Write-Host "4. Copy exported world folder to server/israel/" -ForegroundColor Yellow

Write-Host "`n=== Done! ===" -ForegroundColor Green
Write-Host "Next steps:" -ForegroundColor White
Write-Host "  1. Accept EULA in server/eula.txt" -ForegroundColor Gray
Write-Host "  2. Download plugins listed above" -ForegroundColor Gray
Write-Host "  3. Create Israel map with WorldPainter" -ForegroundColor Gray
Write-Host "  4. Run server/start.bat" -ForegroundColor Gray
Write-Host "  5. Configure quests (see quests/ folder for templates)" -ForegroundColor Gray
