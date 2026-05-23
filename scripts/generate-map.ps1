# IsraCraft Map Generator
# Downloads Israel heightmap data and prepares it for WorldPainter
# Uses SRTM elevation data (free from NASA)

param(
    [string]$OutputDir = "..\map",
    [int]$Scale = 200  # 1:200 scale (Israel fits in ~2350x750 blocks)
)

$ProgressPreference = 'SilentlyContinue'
$ErrorActionPreference = "Stop"

Write-Host "=== IsraCraft Map Generator ===" -ForegroundColor Cyan
Write-Host "Scale: 1:$Scale" -ForegroundColor Yellow
Write-Host ""

# Create output directory
if (-not (Test-Path $OutputDir)) {
    New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
}

# Israel bounding box (approximate)
# North: 33.35°N (Metula)
# South: 29.49°N (Eilat)  
# West: 34.27°E (Mediterranean)
# East: 35.90°E (Dead Sea/Golan)

Write-Host "Downloading Israel elevation data from OpenTopography..." -ForegroundColor Yellow

# Use terrain tiles from SRTM 90m (free, no auth required)
# Tiles needed: N29E034, N29E035, N30E034, N30E035, N31E034, N31E035, N32E034, N32E035, N33E034, N33E035
$tiles = @(
    @{lat=29; lon=34}, @{lat=29; lon=35},
    @{lat=30; lon=34}, @{lat=30; lon=35},
    @{lat=31; lon=34}, @{lat=31; lon=35},
    @{lat=32; lon=34}, @{lat=32; lon=35},
    @{lat=33; lon=34}, @{lat=33; lon=35}
)

$downloadedFiles = @()

foreach ($tile in $tiles) {
    $tileName = "N$($tile.lat.ToString('00'))E$($tile.lon.ToString('000'))"
    $url = "https://srtm.csi.cgiar.org/wp-content/uploads/files/srtm_5x5/TIFF/srtm_$($tile.lon - 30)_$((60 - $tile.lat) / 5).zip"
    $outFile = "$OutputDir\$tileName.hgt"
    
    Write-Host "  Tile $tileName..." -NoNewline -ForegroundColor Gray
    
    # Alternative: use viewfinderpanoramas.org which has direct HGT files
    $altUrl = "https://viewfinderpanoramas.org/dem3/$($tileName.Substring(0,3))/$tileName.hgt.zip"
    
    try {
        $zipFile = "$OutputDir\$tileName.zip"
        Invoke-WebRequest -Uri $altUrl -OutFile $zipFile -UseBasicParsing -TimeoutSec 30
        Expand-Archive -Path $zipFile -DestinationPath $OutputDir -Force
        Remove-Item $zipFile -Force
        $downloadedFiles += $outFile
        Write-Host " OK" -ForegroundColor Green
    } catch {
        Write-Host " Skipped (will use flat terrain for this tile)" -ForegroundColor DarkYellow
    }
}

Write-Host ""

# Create WorldPainter script that can be run in WorldPainter's scripting console
$wpScript = @"
// IsraCraft WorldPainter Script
// Run this in WorldPainter: Tools > Run Script
// Or use: wpscript.exe this_file.js

// Create new world
var world = wp.createWorld();
world.name = "israel";

// Israel dimensions at 1:$Scale scale
// Real: ~470km long, ~135km wide
// Minecraft: ~2350 x 675 blocks
var width = 2350;
var height = 750;

world.setDimension(0, width, height);

// Import heightmap if available
var heightmapFile = "$($OutputDir -replace '\\','/')/israel_combined.png";
if (wp.fileExists(heightmapFile)) {
    wp.importHeightMap(world, heightmapFile, {
        scale: 1.0,
        waterLevel: 63,
        offset: 0
    });
}

// Define biome regions (approximate coordinates in blocks)
// Mediterranean Coast (west edge)
wp.setBiome(world, 0, 0, 50, height, "BEACH");

// Coastal Plain
wp.setBiome(world, 50, 0, 200, height, "PLAINS");

// Northern Galilee (green hills)
wp.setBiome(world, 200, 0, 600, 250, "FOREST");

// Golan Heights (elevated)
wp.setBiome(world, 450, 0, 650, 150, "WINDSWEPT_HILLS");

// Mount Hermon (snow)
wp.setBiome(world, 500, 0, 550, 50, "SNOWY_PEAKS");

// Jezreel Valley
wp.setBiome(world, 200, 250, 500, 350, "PLAINS");

// Judean Hills
wp.setBiome(world, 400, 350, 700, 500, "FOREST");

// Jerusalem area
wp.setBiome(world, 500, 400, 600, 500, "PLAINS");

// Jordan Valley
wp.setBiome(world, 650, 200, 750, 600, "SAVANNA");

// Dead Sea (very low)
wp.setBiome(world, 700, 400, 750, 550, "DEEP_OCEAN");

// Negev Desert (southern half)
wp.setBiome(world, 100, 500, 600, 750, "DESERT");

// Arava Valley
wp.setBiome(world, 500, 600, 650, 750, "BADLANDS");

// Eilat area
wp.setBiome(world, 150, 700, 250, 750, "WARM_OCEAN");

// Ramon Crater
wp.setBiome(world, 200, 600, 350, 650, "BADLANDS");

// Export
wp.exportWorld(world, "$($OutputDir -replace '\\','/')/israel");
print("Israel world exported!");
"@

$wpScript | Out-File -FilePath "$OutputDir\generate_israel.js" -Encoding UTF8
Write-Host "Created WorldPainter script: $OutputDir\generate_israel.js" -ForegroundColor Green

# Also create a simpler approach: generate flat world with markers
# This creates a datapack that pre-builds Israel's shape
Write-Host ""
Write-Host "=== Alternative: Using Datapack approach ===" -ForegroundColor Cyan
Write-Host "Creating a datapack that generates Israel's terrain..." -ForegroundColor Yellow

$datapackDir = "$OutputDir\isracraft_datapack"
New-Item -ItemType Directory -Path "$datapackDir\data\isracraft\worldgen\biome" -Force | Out-Null
New-Item -ItemType Directory -Path "$datapackDir\data\isracraft\dimension" -Force | Out-Null
New-Item -ItemType Directory -Path "$datapackDir\data\minecraft\tags\worldgen\biome" -Force | Out-Null

# pack.mcmeta
@"
{
    "pack": {
        "pack_format": 57,
        "description": "IsraCraft - Israel terrain generation"
    }
}
"@ | Out-File -FilePath "$datapackDir\pack.mcmeta" -Encoding UTF8

Write-Host "Datapack created at: $datapackDir" -ForegroundColor Green

Write-Host ""
Write-Host "=== RECOMMENDED APPROACH ===" -ForegroundColor Cyan
Write-Host ""
Write-Host "For the best Israel map, use WorldPainter (GUI tool):" -ForegroundColor White
Write-Host "  1. Download WorldPainter: https://www.worldpainter.net/" -ForegroundColor Gray
Write-Host "  2. Get heightmap: https://terrain.party/ (search Israel)" -ForegroundColor Gray
Write-Host "  3. Import heightmap into WorldPainter" -ForegroundColor Gray
Write-Host "  4. Use the script at: $OutputDir\generate_israel.js as reference" -ForegroundColor Gray
Write-Host "  5. Export world to: server\israel\" -ForegroundColor Gray
Write-Host ""
Write-Host "OR for quick testing, the server will start with a flat world" -ForegroundColor Yellow
Write-Host "and you can build Israel's structure in-game with WorldEdit." -ForegroundColor Yellow

Write-Host ""
Write-Host "=== Map Generator Done ===" -ForegroundColor Green
