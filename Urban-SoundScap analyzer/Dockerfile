
FROM openjdk:17-jre-slim

# Install audio system dependencies
RUN apt-get update && \
    apt-get install -y \
    libasound2-dev \
    pulseaudio \
    alsa-utils \
    && rm -rf /var/lib/apt/lists/*

# Create app directory
WORKDIR /app

# Copy application JAR
COPY build/libs/urban-soundscape-analyzer-1.0.jar app.jar

# Copy frontend classes
COPY frontend/ frontend/
COPY aws-config/ aws-config/

# Create logs directory
RUN mkdir -p /app/logs

# Set environment variables
ENV JAVA_OPTS="-Xms512m -Xmx2g -Djava.awt.headless=false"
ENV SPRING_PROFILES_ACTIVE=prod

# Expose port
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8080/actuator/health || exit 1

# Run application
CMD java $JAVA_OPTS -jar app.jar
