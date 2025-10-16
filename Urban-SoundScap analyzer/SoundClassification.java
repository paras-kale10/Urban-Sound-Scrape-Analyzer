
package com.urbansound.model;

import com.fasterxml.jackson.annotation.JsonFormat;
import java.time.LocalDateTime;

/**
 * Model class representing a sound classification result
 */
public class SoundClassification {
    private String id;
    private String soundClass;
    private double confidence;

    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss")
    private LocalDateTime timestamp;

    private String filename;
    private boolean emergency;
    private String location;
    private String alertStatus;

    // Default constructor
    public SoundClassification() {
        this.timestamp = LocalDateTime.now();
        this.id = generateId();
    }

    // Full constructor
    public SoundClassification(String soundClass, double confidence, long timestampMillis, 
                             String filename, boolean emergency, String location) {
        this.soundClass = soundClass;
        this.confidence = confidence;
        this.timestamp = LocalDateTime.now();
        this.filename = filename;
        this.emergency = emergency;
        this.location = location;
        this.alertStatus = emergency ? "EMERGENCY" : "NORMAL";
        this.id = generateId();
    }

    private String generateId() {
        return "SC_" + System.currentTimeMillis() + "_" + Math.random();
    }

    // Getters and setters
    public String getId() { return id; }
    public void setId(String id) { this.id = id; }

    public String getSoundClass() { return soundClass; }
    public void setSoundClass(String soundClass) { this.soundClass = soundClass; }

    public double getConfidence() { return confidence; }
    public void setConfidence(double confidence) { this.confidence = confidence; }

    public LocalDateTime getTimestamp() { return timestamp; }
    public void setTimestamp(LocalDateTime timestamp) { this.timestamp = timestamp; }

    public String getFilename() { return filename; }
    public void setFilename(String filename) { this.filename = filename; }

    public boolean isEmergency() { return emergency; }
    public void setEmergency(boolean emergency) { 
        this.emergency = emergency;
        this.alertStatus = emergency ? "EMERGENCY" : "NORMAL";
    }

    public String getLocation() { return location; }
    public void setLocation(String location) { this.location = location; }

    public String getAlertStatus() { return alertStatus; }
    public void setAlertStatus(String alertStatus) { this.alertStatus = alertStatus; }

    @Override
    public String toString() {
        return String.format("SoundClassification{class='%s', confidence=%.2f, emergency=%s, time=%s}",
                           soundClass, confidence, emergency, timestamp);
    }
}
