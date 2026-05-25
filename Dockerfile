FROM eclipse-temurin:25-jre-jammy

# Create minecraft user
RUN useradd -m -d /opt/minecraft -s /bin/bash minecraft

WORKDIR /opt/minecraft

# Download Purpur (Paper fork supporting MC 26.1.2)
RUN apt-get update && apt-get install -y curl jq && rm -rf /var/lib/apt/lists/* \
    && PURPUR_BUILD=$(curl -s "https://api.purpurmc.org/v2/purpur/26.1.2" | jq '.builds.all[-1]') \
    && curl -o paper.jar "https://api.purpurmc.org/v2/purpur/26.1.2/${PURPUR_BUILD}/download"

# Download plugins
RUN mkdir -p plugins \
    && curl -L -o plugins/WorldEdit.jar "https://cdn.modrinth.com/data/1u6JkXh5/versions/yDUBafTJ/worldedit-bukkit-7.4.3.jar" \
    && curl -L -o plugins/BlueMap.jar "https://cdn.modrinth.com/data/swbUV1cr/versions/yzncnT0V/bluemap-5.20-spigot.jar" \
    && curl -L -o plugins/EssentialsX.jar "https://ci.ender.zone/job/EssentialsX/lastSuccessfulBuild/artifact/jars/EssentialsX-2.22.0-dev+112-5baf239.jar" \
    && curl -L -o plugins/EssentialsXSpawn.jar "https://ci.ender.zone/job/EssentialsX/lastSuccessfulBuild/artifact/jars/EssentialsXSpawn-2.22.0-dev+112-5baf239.jar" \
    && curl -L -o plugins/Multiverse-Core.jar "https://cdn.modrinth.com/data/3wmN97b8/versions/OGgIkbOl/multiverse-core-5.7.0-pre.1.jar"

# Copy server configuration
COPY server/server.properties .
COPY server/eula.txt .

# Set permissions
RUN chown -R minecraft:minecraft /opt/minecraft

USER minecraft

# Expose ports: MC server + BlueMap
EXPOSE 25565 8123

# Start server
CMD ["java", "-Xms2G", "-Xmx3G", "-XX:+UseG1GC", "-XX:+ParallelRefProcEnabled", "-XX:MaxGCPauseMillis=200", "-jar", "paper.jar", "--nogui"]
