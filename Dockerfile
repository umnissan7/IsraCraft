FROM eclipse-temurin:21-jre-jammy

# Create minecraft user
RUN useradd -m -d /opt/minecraft -s /bin/bash minecraft

WORKDIR /opt/minecraft

# Download Paper MC
RUN apt-get update && apt-get install -y curl jq && rm -rf /var/lib/apt/lists/* \
    && PAPER_BUILD=$(curl -s "https://api.papermc.io/v2/projects/paper/versions/1.21.4/builds" | jq '.builds[-1].build') \
    && curl -o paper.jar "https://api.papermc.io/v2/projects/paper/versions/1.21.4/builds/${PAPER_BUILD}/downloads/paper-1.21.4-${PAPER_BUILD}.jar"

# Download plugins
RUN mkdir -p plugins \
    && curl -L -o plugins/BetonQuest.jar "https://cdn.modrinth.com/data/VFNTqoOS/versions/qFWKW64f/BetonQuest.jar" \
    && curl -L -o plugins/WorldEdit.jar "https://cdn.modrinth.com/data/1u6JkXh5/versions/HJxMlCnL/worldedit-bukkit-7.3.9-dist.jar" \
    && curl -L -o plugins/Dynmap.jar "https://cdn.modrinth.com/data/fRQREgAc/versions/GzJsAjev/Dynmap-3.7-SNAPSHOT-spigot.jar" \
    && curl -L -o plugins/EssentialsX.jar "https://cdn.modrinth.com/data/bGOIcoHk/versions/DOi2YGPB/EssentialsX-2.20.1.jar" \
    && curl -L -o plugins/EssentialsXSpawn.jar "https://cdn.modrinth.com/data/bGOIcoHk/versions/DOi2YGPB/EssentialsXSpawn-2.20.1.jar" \
    && curl -L -o plugins/Multiverse-Core.jar "https://cdn.modrinth.com/data/3wmN97b8/versions/xHHhfqvP/multiverse-core-4.3.14.jar"

# Copy server configuration
COPY server/server.properties .
COPY server/eula.txt .

# Set permissions
RUN chown -R minecraft:minecraft /opt/minecraft

USER minecraft

# Expose ports: MC server + Dynmap
EXPOSE 25565 8123

# Start server
CMD ["java", "-Xms2G", "-Xmx3G", "-XX:+UseG1GC", "-XX:+ParallelRefProcEnabled", "-XX:MaxGCPauseMillis=200", "-jar", "paper.jar", "--nogui"]
