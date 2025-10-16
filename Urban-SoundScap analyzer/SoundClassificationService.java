
package com.urbansound.service;

import com.urbansound.model.SoundClassification;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Map;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Service for AI-powered sound classification
 */
@Service
public class SoundClassificationService {

    @Autowired
    private DatabaseService databaseService;

    // Simulated CNN model for sound classification
    private final Map<String, Double> soundClassThresholds = Map.of(
        "Emergency Siren", 0.85,
        "Car Crash", 0.80,
        "Gunshot", 0.90,
        "Normal Traffic", 0.70,
        "Crowd Noise", 0.75
    );

    private final String[] emergencySounds = {"Emergency Siren", "Car Crash", "Gunshot"};

    public SoundClassification classifyAudio(byte[] audioData, String filename) {
        // Extract features from audio data
        double[] features = extractMelSpectrograms(audioData);

        // Run through CNN model (simulated)
        Map<String, Double> predictions = runCNNModel(features);

        // Get the highest confidence prediction
        String predictedClass = getPredictedClass(predictions);
        double confidence = predictions.get(predictedClass);

        // Create classification result
        SoundClassification classification = new SoundClassification(
            predictedClass,
            confidence,
            System.currentTimeMillis(),
            filename,
            isEmergencySound(predictedClass),
            "Urban Area - Sector 7" // Mock location
        );

        return classification;
    }

    public SoundClassification classifyRealTimeAudio(byte[] audioData) {
        return classifyAudio(audioData, "real-time-stream");
    }

    private double[] extractMelSpectrograms(byte[] audioData) {
        // Simulated feature extraction
        // In real implementation, this would convert audio to mel-spectrograms
        double[] features = new double[128]; // 128 mel-frequency features

        for (int i = 0; i < features.length; i++) {
            features[i] = ThreadLocalRandom.current().nextDouble(-1.0, 1.0);
        }

        return features;
    }

    private Map<String, Double> runCNNModel(double[] features) {
        // Simulated CNN model prediction
        // In real implementation, this would use TensorFlow or PyTorch model

        Map<String, Double> predictions = Map.of(
            "Emergency Siren", ThreadLocalRandom.current().nextDouble(0.1, 0.95),
            "Car Crash", ThreadLocalRandom.current().nextDouble(0.1, 0.90),
            "Gunshot", ThreadLocalRandom.current().nextDouble(0.1, 0.85),
            "Normal Traffic", ThreadLocalRandom.current().nextDouble(0.3, 0.80),
            "Crowd Noise", ThreadLocalRandom.current().nextDouble(0.2, 0.75)
        );

        return predictions;
    }

    private String getPredictedClass(Map<String, Double> predictions) {
        return predictions.entrySet().stream()
            .max(Map.Entry.comparingByValue())
            .map(Map.Entry::getKey)
            .orElse("Unknown");
    }

    private boolean isEmergencySound(String soundClass) {
        for (String emergencySound : emergencySounds) {
            if (emergencySound.equals(soundClass)) {
                return true;
            }
        }
        return false;
    }

    public List<SoundClassification> getRecentClassifications(int limit) {
        return databaseService.getRecentClassifications(limit);
    }

    public List<SoundClassification> getEmergencyAlerts(int hours) {
        return databaseService.getEmergencyAlerts(hours);
    }
}
