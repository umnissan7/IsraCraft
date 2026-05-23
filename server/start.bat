@echo off
title IsraCraft - Israel Minecraft Server
cd /d "%~dp0"

echo ========================================
echo   IsraCraft Server - Starting...
echo   Paper MC 1.21.4 / Java 21
echo ========================================
echo.

REM Aikar's optimized JVM flags for Paper MC
java -Xms2G -Xmx4G ^
  -XX:+UseG1GC ^
  -XX:+ParallelRefProcEnabled ^
  -XX:MaxGCPauseMillis=200 ^
  -XX:+UnlockExperimentalVMOptions ^
  -XX:+DisableExplicitGC ^
  -XX:+AlwaysPreTouch ^
  -XX:G1NewSizePercent=30 ^
  -XX:G1MaxNewSizePercent=40 ^
  -XX:G1HeapRegionSize=8M ^
  -XX:G1ReservePercent=20 ^
  -XX:G1HeapWastePercent=5 ^
  -XX:G1MixedGCCountTarget=4 ^
  -XX:InitiatingHeapOccupancyPercent=15 ^
  -XX:G1MixedGCLiveThresholdPercent=90 ^
  -XX:G1RSetUpdatingPauseTimePercent=5 ^
  -XX:SurvivorRatio=32 ^
  -XX:+PerfDisableSharedMem ^
  -XX:MaxTenuringThreshold=1 ^
  --add-modules=jdk.incubator.vector ^
  -jar paper.jar --nogui

echo.
echo Server stopped. Press any key to exit.
pause >nul
