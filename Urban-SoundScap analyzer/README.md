
# Urban Soundscape Analyzer for Public Safety

A comprehensive AI-powered system for real-time urban sound classification and emergency detection, built with Java Swing (frontend), Spring Boot (backend), and AWS cloud services.

## 📋 Project Overview

The Urban Soundscape Analyzer is designed to:
- **Detect and classify urban sounds in real-time**
- **Automatically alert emergency services** when dangerous sounds are detected
- **Provide a user-friendly interface** for monitoring and analysis
- **Scale across multiple cities** with cloud infrastructure

### Key Features
- ✅ Real-time audio processing and classification
- ✅ AI-powered emergency sound detection (sirens, crashes, gunshots)
- ✅ Java Swing desktop GUI with waveform visualization
- ✅ Spring Boot REST API backend
- ✅ AWS cloud integration (Lambda, S3, DynamoDB)
- ✅ Automatic emergency alert system
- ✅ Comprehensive logging and monitoring

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Java Swing    │    │   Spring Boot   │    │   AWS Services  │
│   Frontend      │◄──►│   Backend       │◄──►│   (Cloud)       │
│                 │    │                 │    │                 │
│ • MainFrame     │    │ • REST API      │    │ • Lambda        │
│ • Audio Display │    │ • Audio Proc.   │    │ • S3 Storage    │
│ • Controls      │    │ • Classification│    │ • DynamoDB      │
│ • Alerts        │    │ • Emergency     │    │ • SNS Alerts    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Java 17 or higher
- Maven 3.6+
- AWS Account with configured credentials
- IDE (IntelliJ IDEA or Eclipse recommended)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-org/urban-soundscape-analyzer.git
   cd urban-soundscape-analyzer
   ```

2. **Set up AWS Infrastructure**
   ```bash
   # Deploy CloudFormation stack
   aws cloudformation deploy \
     --template-file aws-config/CloudFormation-template.yml \
     --stack-name urban-sound-analyzer \
     --capabilities CAPABILITY_IAM
   ```

3. **Configure Application**
   ```bash
   # Copy and customize configuration
   cp aws-config/application.yml src/main/resources/
   # Update AWS credentials and resource names
   ```

4. **Build Backend**
   ```bash
   # Build Spring Boot application
   mvn clean package
   ```

5. **Run Backend**
   ```bash
   # Start Spring Boot server
   java -jar target/urban-soundscape-analyzer-1.0.jar
   ```

6. **Run Frontend**
   ```bash
   # Compile and run Java Swing application
   javac -cp ".:lib/*" frontend/MainFrame.java
   java -cp ".:lib/*" com.urbansound.frontend.MainFrame
   ```

## 📱 Usage Guide

### Desktop Application (Java Swing)

1. **Start Monitoring**
   - Click "Start Monitoring" to begin real-time audio capture
   - Observe waveform visualization in the main display panel
   - Monitor classification results in real-time

2. **Upload Audio Files**
   - Use "Upload Audio" to analyze pre-recorded files
   - Supports WAV, MP3, and MP4 formats
   - View classification results immediately

3. **Emergency Alerts**
   - Red alerts appear when emergency sounds are detected
   - Automatic notifications sent to configured emergency services
   - View alert history and manage settings

### REST API (Spring Boot)

```bash
# Start real-time monitoring
curl -X POST http://localhost:8080/api/sound/start-monitoring

# Upload audio file for analysis
curl -X POST -F "file=@audio.wav" http://localhost:8080/api/sound/upload

# Get recent classifications
curl http://localhost:8080/api/sound/classifications?limit=10

# Get emergency alerts
curl http://localhost:8080/api/sound/emergency-alerts?hours=24
```

## 🧪 Testing

### Unit Tests
```bash
# Run all tests
mvn test

# Run specific test classes
mvn test -Dtest=AudioProcessingServiceTest
mvn test -Dtest=SoundClassificationServiceTest
```

### Integration Tests
```bash
# Run integration tests with AWS services
mvn test -Dtest=*IntegrationTest
```

### Manual Testing
1. **Microphone Testing**: Speak into microphone and verify waveform display
2. **File Upload**: Test with sample audio files (provided in `/test-audio/`)
3. **Emergency Detection**: Use emergency sound samples to test alert system

## ⚙️ Configuration

### Audio Settings
```yaml
audio:
  processing:
    sample-rate: 44100      # Hz
    buffer-size: 4096       # bytes
    classification-interval: 1000  # milliseconds
```

### AWS Configuration
```yaml
aws:
  region: us-east-1
  s3:
    bucket-name: your-audio-bucket
  dynamodb:
    table-name: sound-classifications
  sns:
    emergency-topic-arn: arn:aws:sns:region:account:topic
```

### Alert Configuration
```yaml
alerts:
  confidence-threshold: 0.80
  emergency-contacts:
    - service: "Police"
      phone: "911"
      email: "dispatch@police.gov"
```

## 🚀 Deployment

### Local Development
```bash
# Start backend
mvn spring-boot:run

# Start frontend (separate terminal)
java -cp ".:lib/*" com.urbansound.frontend.MainFrame
```

### Production Deployment
```bash
# Build production JAR
mvn clean package -Pprod

# Deploy to EC2 or container service
docker build -t urban-sound-analyzer .
docker run -p 8080:8080 urban-sound-analyzer
```

### AWS Lambda Deployment
```bash
# Package for Lambda
mvn clean package -Plambda

# Deploy using SAM CLI
sam deploy --guided
```

## 📊 Performance & Monitoring

### Key Metrics
- **Classification Latency**: < 500ms
- **Detection Accuracy**: > 94%
- **System Uptime**: 99.9%
- **False Positive Rate**: < 5%

### Monitoring Tools
- CloudWatch for AWS services monitoring
- Application logs via Logback
- Custom metrics dashboard
- Real-time system status panel

## 🛡️ Security

### Data Protection
- Audio data encrypted at rest (S3)
- Secure transmission (HTTPS/TLS)
- Access control via IAM roles
- No sensitive data in logs

### Privacy Considerations
- Audio processing happens in real-time
- No permanent storage of personal conversations
- Emergency classifications logged only
- GDPR compliant data handling

## 🔧 Troubleshooting

### Common Issues

**Audio input not working**
```bash
# Check microphone permissions
# Verify audio format configuration
# Test with different audio devices
```

**Classification not accurate**
```bash
# Check model confidence thresholds
# Verify audio quality and sample rate
# Review training data compatibility
```

**AWS services not connecting**
```bash
# Verify AWS credentials
# Check IAM permissions
# Test network connectivity
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Create Pull Request

### Development Guidelines
- Follow Java coding conventions
- Write comprehensive tests
- Update documentation
- Use meaningful commit messages

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 📞 Support

- **Email**: support@urbansoundanalyzer.com
- **Documentation**: [Wiki](https://github.com/your-org/urban-soundscape-analyzer/wiki)
- **Issues**: [GitHub Issues](https://github.com/your-org/urban-soundscape-analyzer/issues)

## 🎯 Roadmap

### Version 2.0
- [ ] Mobile app integration
- [ ] Advanced ML model training
- [ ] Multi-city deployment tools
- [ ] Real-time collaboration features

### Version 3.0
- [ ] Computer vision integration
- [ ] Predictive analytics
- [ ] IoT sensor network
- [ ] Advanced reporting dashboard

---

**Developed by**: Paras Kale, P.AKAASH, SARATHI RN, JITEN KUMAR BHUYAN
**Technology Stack**: Java Swing, Spring Boot, AWS, CNN/AI
**Last Updated**: October 2025
