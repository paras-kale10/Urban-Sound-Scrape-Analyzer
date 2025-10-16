
package com.urbansound.service;

import com.urbansound.model.AudioData;
import com.urbansound.model.SoundClassification;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import javax.sound.sampled.*;
import java.io.ByteArrayInputStream;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;

/**
 * Service for real-time audio processing and microphone capture
 */
@Service
public class AudioProcessingService {

    @Autowired
    private SoundClassificationService classificationService;

    @Autowired
    private AwsIntegrationService awsService;

    private TargetDataLine microphone;
    private boolean isMonitoring = false;
    private Thread processingThread;
    private BlockingQueue<byte[]> audioBuffer = new LinkedBlockingQueue<>();

    private static final int SAMPLE_RATE = 44100;
    private static final int SAMPLE_SIZE_BITS = 16;
    private static final int CHANNELS = 1; // Mono
    private static final int BUFFER_SIZE = 4096;

    public void startRealTimeMonitoring() {
        if (!isMonitoring) {
            try {
                setupMicrophone();
                isMonitoring = true;

                processingThread = new Thread(this::processAudioStream);
                processingThread.start();

                System.out.println("Real-time audio monitoring started");
            } catch (LineUnavailableException e) {
                System.err.println("Failed to start audio monitoring: " + e.getMessage());
            }
        }
    }

    public void stopRealTimeMonitoring() {
        if (isMonitoring) {
            isMonitoring = false;

            if (microphone != null && microphone.isOpen()) {
                microphone.stop();
                microphone.close();
            }

            if (processingThread != null) {
                processingThread.interrupt();
            }

            System.out.println("Real-time audio monitoring stopped");
        }
    }

    private void setupMicrophone() throws LineUnavailableException {
        AudioFormat format = new AudioFormat(
            AudioFormat.Encoding.PCM_SIGNED,
            SAMPLE_RATE,
            SAMPLE_SIZE_BITS,
            CHANNELS,
            CHANNELS * SAMPLE_SIZE_BITS / 8,
            SAMPLE_RATE,
            false
        );

        DataLine.Info info = new DataLine.Info(TargetDataLine.class, format);
        microphone = (TargetDataLine) AudioSystem.getLine(info);
        microphone.open(format, BUFFER_SIZE);
        microphone.start();
    }

    private void processAudioStream() {
        byte[] buffer = new byte[BUFFER_SIZE];

        while (isMonitoring && !Thread.currentThread().isInterrupted()) {
            try {
                int bytesRead = microphone.read(buffer, 0, buffer.length);

                if (bytesRead > 0) {
                    byte[] audioChunk = new byte[bytesRead];
                    System.arraycopy(buffer, 0, audioChunk, 0, bytesRead);

                    // Process audio chunk
                    processAudioChunk(audioChunk);
                }

                Thread.sleep(50); // Small delay to prevent overwhelming the system
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                break;
            } catch (Exception e) {
                System.err.println("Error processing audio stream: " + e.getMessage());
            }
        }
    }

    private void processAudioChunk(byte[] audioData) {
        try {
            // Convert audio data to features for classification
            AudioData processedData = extractAudioFeatures(audioData);

            // Classify the audio
            SoundClassification classification = 
                classificationService.classifyRealTimeAudio(audioData);

            // Store classification in database
            awsService.storeClassification(classification);

            // Send emergency alerts if necessary
            if (classification.isEmergency()) {
                awsService.sendEmergencyAlert(classification);
            }

        } catch (Exception e) {
            System.err.println("Error processing audio chunk: " + e.getMessage());
        }
    }

    private AudioData extractAudioFeatures(byte[] audioData) {
        // Convert byte array to audio samples
        double[] samples = bytesToDoubles(audioData);

        // Calculate basic features
        double amplitude = calculateAmplitude(samples);
        double[] spectralFeatures = calculateSpectralFeatures(samples);

        return new AudioData(samples, amplitude, spectralFeatures, System.currentTimeMillis());
    }

    private double[] bytesToDoubles(byte[] audioData) {
        double[] samples = new double[audioData.length / 2];

        for (int i = 0; i < samples.length; i++) {
            int sample = (audioData[i * 2 + 1] << 8) | (audioData[i * 2] & 0xFF);
            samples[i] = sample / 32768.0; // Normalize to [-1, 1]
        }

        return samples;
    }

    private double calculateAmplitude(double[] samples) {
        double sum = 0;
        for (double sample : samples) {
            sum += sample * sample;
        }
        return Math.sqrt(sum / samples.length);
    }

    private double[] calculateSpectralFeatures(double[] samples) {
        // Simplified spectral feature extraction
        // In a real implementation, this would use FFT
        double[] features = new double[10];

        // Calculate energy in different frequency bands
        for (int i = 0; i < features.length; i++) {
            int start = i * samples.length / features.length;
            int end = (i + 1) * samples.length / features.length;

            double energy = 0;
            for (int j = start; j < end && j < samples.length; j++) {
                energy += samples[j] * samples[j];
            }
            features[i] = energy / (end - start);
        }

        return features;
    }

    public SoundClassification processUploadedFile(byte[] fileData, String filename) {
        try {
            AudioData audioData = extractAudioFeatures(fileData);
            SoundClassification classification = 
                classificationService.classifyAudio(fileData, filename);

            // Store in AWS
            awsService.storeAudioFile(fileData, filename);
            awsService.storeClassification(classification);

            return classification;
        } catch (Exception e) {
            throw new RuntimeException("Failed to process uploaded file", e);
        }
    }
}
