
# Deployment Guide - Urban Soundscape Analyzer

## 🎯 Deployment Overview

This guide provides step-by-step instructions for deploying the Urban Soundscape Analyzer in various environments.

## 📋 Prerequisites

### System Requirements
- **Java**: OpenJDK 17 or higher
- **Maven**: 3.6 or higher  
- **AWS CLI**: Latest version
- **Memory**: Minimum 4GB RAM
- **Storage**: 10GB free space
- **Network**: Internet connectivity for AWS services

### AWS Account Setup
1. Create AWS account
2. Configure IAM user with appropriate permissions
3. Install and configure AWS CLI
4. Set up billing alerts

## 🏗️ AWS Infrastructure Deployment

### Step 1: Deploy CloudFormation Stack

```bash
# Navigate to project directory
cd urban-soundscape-analyzer

# Deploy infrastructure
aws cloudformation deploy \
  --template-file aws-config/CloudFormation-template.yml \
  --stack-name urban-sound-analyzer \
  --parameter-overrides \
    BucketName=your-unique-bucket-name \
    TableName=sound-classifications \
  --capabilities CAPABILITY_IAM \
  --region us-east-1
```

### Step 2: Verify AWS Resources

```bash
# Check stack status
aws cloudformation describe-stacks --stack-name urban-sound-analyzer

# Verify S3 bucket
aws s3 ls s3://your-unique-bucket-name

# Check DynamoDB table
aws dynamodb describe-table --table-name sound-classifications

# Test Lambda function
aws lambda invoke --function-name sound-classifier-function test-output.json
```

## 🚀 Application Deployment

### Development Environment

#### Backend Deployment
```bash
# Clone repository
git clone https://github.com/your-org/urban-soundscape-analyzer.git
cd urban-soundscape-analyzer

# Configure application properties
cp aws-config/application.yml src/main/resources/application.yml

# Update configuration with your AWS resource names
nano src/main/resources/application.yml

# Build application
mvn clean package -DskipTests

# Run Spring Boot application
java -jar target/urban-soundscape-analyzer-1.0.jar
```

#### Frontend Deployment
```bash
# Create library directory
mkdir -p lib

# Download required dependencies (if not using Maven)
# Add Spring Boot, AWS SDK, and other dependencies to lib/

# Compile frontend classes
javac -cp ".:lib/*" frontend/*.java

# Run main application
java -cp ".:lib/*:frontend/" com.urbansound.frontend.MainFrame
```

### Production Environment

#### Docker Deployment
```dockerfile
# Create Dockerfile
FROM openjdk:17-jre-slim

# Set working directory
WORKDIR /app

# Copy application JAR
COPY target/urban-soundscape-analyzer-1.0.jar app.jar

# Copy frontend classes
COPY frontend/ frontend/

# Install audio libraries
RUN apt-get update && apt-get install -y \
    libasound2-dev \
    pulseaudio \
    && rm -rf /var/lib/apt/lists/*

# Expose port
EXPOSE 8080

# Run application
CMD ["java", "-jar", "app.jar"]
```

```bash
# Build Docker image
docker build -t urban-sound-analyzer:latest .

# Run container
docker run -d \
  --name urban-sound-analyzer \
  -p 8080:8080 \
  -e AWS_ACCESS_KEY_ID=your_access_key \
  -e AWS_SECRET_ACCESS_KEY=your_secret_key \
  -e AWS_REGION=us-east-1 \
  urban-sound-analyzer:latest
```

#### EC2 Deployment
```bash
# Launch EC2 instance (t3.medium or larger)
# Connect to instance
ssh -i your-key.pem ec2-user@your-ec2-instance

# Install Java and dependencies
sudo yum update -y
sudo yum install -y java-17-openjdk-devel git maven

# Clone and build application
git clone https://github.com/your-org/urban-soundscape-analyzer.git
cd urban-soundscape-analyzer
mvn clean package

# Create systemd service
sudo nano /etc/systemd/system/urban-sound-analyzer.service
```

SystemD service configuration:
```ini
[Unit]
Description=Urban Soundscape Analyzer
After=network.target

[Service]
Type=simple
User=ec2-user
WorkingDirectory=/home/ec2-user/urban-soundscape-analyzer
ExecStart=/usr/bin/java -jar target/urban-soundscape-analyzer-1.0.jar
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl enable urban-sound-analyzer
sudo systemctl start urban-sound-analyzer
sudo systemctl status urban-sound-analyzer
```

## 🔧 Configuration Management

### Environment-Specific Configuration

#### Development (application-dev.yml)
```yaml
server:
  port: 8080

logging:
  level:
    com.urbansound: DEBUG

aws:
  s3:
    bucket-name: dev-urban-sound-analyzer
  dynamodb:
    table-name: dev-sound-classifications
```

#### Production (application-prod.yml)
```yaml
server:
  port: 8080

logging:
  level:
    com.urbansound: INFO

aws:
  s3:
    bucket-name: prod-urban-sound-analyzer
  dynamodb:
    table-name: prod-sound-classifications
```

### Environment Variables
```bash
# Set AWS credentials
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_REGION=us-east-1

# Set application profile
export SPRING_PROFILES_ACTIVE=prod

# Set custom configuration
export SPRING_CONFIG_LOCATION=classpath:/application.yml,/opt/config/custom.yml
```

## 📊 Monitoring and Health Checks

### Application Health Endpoints
```bash
# Health check
curl http://localhost:8080/actuator/health

# Metrics
curl http://localhost:8080/actuator/metrics

# Application info
curl http://localhost:8080/actuator/info
```

### AWS Monitoring Setup
```bash
# Create CloudWatch alarms
aws cloudwatch put-metric-alarm \
  --alarm-name "UrbanSoundAnalyzer-HighCPU" \
  --alarm-description "High CPU usage" \
  --metric-name CPUUtilization \
  --namespace AWS/EC2 \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 2
```

## 🔐 Security Configuration

### SSL/TLS Setup
```yaml
# Enable HTTPS
server:
  port: 8443
  ssl:
    enabled: true
    key-store: classpath:keystore.p12
    key-store-password: changeit
    key-store-type: PKCS12
```

### Firewall Rules
```bash
# Allow HTTP/HTTPS traffic
sudo ufw allow 80
sudo ufw allow 443
sudo ufw allow 8080

# Restrict SSH access
sudo ufw allow from your-ip-address to any port 22
```

## 🚨 Backup and Recovery

### Database Backup
```bash
# Enable DynamoDB point-in-time recovery
aws dynamodb put-backup-policy \
  --table-name sound-classifications \
  --backup-policy BackupEnabled=true

# Create manual backup
aws dynamodb create-backup \
  --table-name sound-classifications \
  --backup-name sound-classifications-backup-$(date +%Y%m%d)
```

### Application Backup
```bash
# Backup application and configuration
tar -czf urban-sound-analyzer-backup-$(date +%Y%m%d).tar.gz \
  /opt/urban-sound-analyzer/ \
  /etc/systemd/system/urban-sound-analyzer.service
```

## 🔄 Update and Maintenance

### Application Updates
```bash
# Stop application
sudo systemctl stop urban-sound-analyzer

# Backup current version
cp target/urban-soundscape-analyzer-1.0.jar backups/

# Update code
git pull origin main
mvn clean package

# Start application
sudo systemctl start urban-sound-analyzer

# Verify update
curl http://localhost:8080/actuator/health
```

### AWS Resource Updates
```bash
# Update CloudFormation stack
aws cloudformation update-stack \
  --stack-name urban-sound-analyzer \
  --template-body file://aws-config/CloudFormation-template.yml \
  --capabilities CAPABILITY_IAM
```

## 📞 Troubleshooting

### Common Issues

**Issue**: Application won't start
```bash
# Check Java version
java -version

# Check port availability
netstat -tlnp | grep 8080

# Check logs
journalctl -u urban-sound-analyzer -f
```

**Issue**: AWS services not accessible
```bash
# Verify credentials
aws sts get-caller-identity

# Test S3 access
aws s3 ls

# Check IAM permissions
aws iam get-user
```

**Issue**: Audio input not working
```bash
# List audio devices
arecord -l

# Test audio recording
arecord -D plughw:0,0 -f cd test.wav

# Check permissions
ls -l /dev/snd/
```

## 📈 Performance Optimization

### JVM Tuning
```bash
# Production JVM options
java -Xms2g -Xmx4g \
     -XX:+UseG1GC \
     -XX:MaxGCPauseMillis=200 \
     -XX:+HeapDumpOnOutOfMemoryError \
     -jar target/urban-soundscape-analyzer-1.0.jar
```

### Database Optimization
```bash
# Enable DynamoDB auto scaling
aws application-autoscaling register-scalable-target \
  --service-namespace dynamodb \
  --resource-id table/sound-classifications \
  --scalable-dimension dynamodb:table:ReadCapacityUnits \
  --min-capacity 5 \
  --max-capacity 100
```

---

This deployment guide provides comprehensive instructions for deploying the Urban Soundscape Analyzer in various environments. Follow the appropriate sections based on your deployment needs and environment constraints.
