# Let me analyze the hackathon PPT content and create a project structure
import json
import pandas as pd

# Extract key information from the PPT
ppt_data = {
    "project_title": "Urban Soundscape Analyzer for Public Safety",
    "team_members": ["Paras Kale", "P.AKAASH", "SARATHI RN", "JITEN KUMAR BHUYAN"],
    "objectives": [
        "Build an AI-powered system that can detect and classify urban sounds in real time",
        "Reduce response delays for emergency services",
        "Create a scalable and cost-effective model deployable across cities",
        "Ensure high accuracy in detecting emergency sounds (sirens, crashes, gunshots, etc.)"
    ],
    "key_requirements": [
        "Real-time detection and classification",
        "High accuracy for emergency sounds",
        "Scalability and cost-effectiveness",
        "Alerting authorities"
    ],
    "methodology": {
        "data_collection": "Use datasets (e.g., UrbanSound8K), Convert audio into Mel-spectrograms",
        "model_development": "Train a CNN model for sound classification, Fine-tune for emergency-related sounds",
        "system_design": "IoT devices/microphones at street level, Real-time audio streaming to backend server",
        "backend_processing": "FastAPI / Go for real-time handling, AI model deployed on server/cloud",
        "output_alerts": "Classified sounds displayed on dashboard, Alerts sent to emergency services"
    },
    "use_case": "Car crash detection in monitored urban area",
    "technology_stack": {
        "frontend": "Java Swing (as per requirements)",
        "backend": "Java Spring Boot (as per requirements)",
        "cloud": "AWS (Lambda, S3, DynamoDB as per requirements)",
        "ai_model": "CNN for sound classification",
        "data_source": "UrbanSound8K dataset"
    },
    "class_diagram_components": [
        "MainFrame (javax.swing.JFrame)",
        "SoundDisplayPanel (javax.swing.JPanel)",
        "AlertService",
        "BackendService",
        "AudioSource",
        "AudioProcessor",
        "SoundClassifier",
        "FeatureExtractor",
        "DashLogger",
        "NotificationGateway"
    ]
}

# Create project structure
project_structure = {
    "frontend": {
        "technology": "Java Swing",
        "main_classes": [
            "MainFrame - Main application window",
            "SoundDisplayPanel - Real-time audio visualization",
            "AlertPanel - Emergency alerts display",
            "ControlPanel - Start/Stop monitoring controls",
            "SettingsPanel - Configuration settings"
        ]
    },
    "backend": {
        "technology": "Java Spring Boot",
        "main_classes": [
            "SoundAnalysisController - REST API endpoints",
            "AudioProcessingService - Real-time audio processing",
            "SoundClassificationService - AI model integration",
            "AlertService - Emergency notification system",
            "AudioSourceService - Microphone/IoT device management",
            "DatabaseService - DynamoDB integration"
        ]
    },
    "aws_components": [
        "AWS Lambda - Audio processing functions",
        "Amazon S3 - Audio file storage",
        "Amazon DynamoDB - Classification results storage",
        "AWS API Gateway - REST API management",
        "Amazon SNS - Emergency notifications"
    ],
    "ai_model": {
        "type": "Convolutional Neural Network (CNN)",
        "dataset": "UrbanSound8K",
        "preprocessing": "Mel-spectrogram conversion",
        "target_classes": ["sirens", "crashes", "gunshots", "normal_traffic", "crowd_noise"]
    }
}

print("Urban Soundscape Analyzer Project Analysis Complete")
print("=" * 60)
print(f"Project: {ppt_data['project_title']}")
print(f"Team: {', '.join(ppt_data['team_members'])}")
print("\nKey Technologies:")
print(f"- Frontend: {project_structure['frontend']['technology']}")
print(f"- Backend: {project_structure['backend']['technology']}")
print(f"- Cloud: AWS (Lambda, S3, DynamoDB)")
print(f"- AI Model: {project_structure['ai_model']['type']}")

# Save project analysis
with open('project_analysis.json', 'w') as f:
    json.dump({'ppt_data': ppt_data, 'project_structure': project_structure}, f, indent=2)

print("\nProject analysis saved to project_analysis.json")