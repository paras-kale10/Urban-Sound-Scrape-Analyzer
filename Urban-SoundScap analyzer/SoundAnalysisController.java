
package com.urbansound.controller;

import com.urbansound.model.SoundClassification;
import com.urbansound.service.AudioProcessingService;
import com.urbansound.service.SoundClassificationService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

/**
 * REST Controller for sound analysis operations
 */
@RestController
@RequestMapping("/api/sound")
@CrossOrigin(origins = "*")
public class SoundAnalysisController {

    @Autowired
    private AudioProcessingService audioProcessingService;

    @Autowired
    private SoundClassificationService classificationService;

    @PostMapping("/upload")
    public ResponseEntity<SoundClassification> uploadAndAnalyze(
            @RequestParam("file") MultipartFile file) {
        try {
            // Process uploaded audio file
            byte[] audioData = file.getBytes();
            SoundClassification classification = 
                classificationService.classifyAudio(audioData, file.getOriginalFilename());

            return ResponseEntity.ok(classification);
        } catch (Exception e) {
            return ResponseEntity.badRequest().build();
        }
    }

    @PostMapping("/analyze")
    public ResponseEntity<SoundClassification> analyzeRealTimeAudio(
            @RequestBody byte[] audioData) {
        try {
            SoundClassification classification = 
                classificationService.classifyRealTimeAudio(audioData);
            return ResponseEntity.ok(classification);
        } catch (Exception e) {
            return ResponseEntity.badRequest().build();
        }
    }

    @GetMapping("/classifications")
    public ResponseEntity<List<SoundClassification>> getRecentClassifications(
            @RequestParam(defaultValue = "50") int limit) {
        List<SoundClassification> classifications = 
            classificationService.getRecentClassifications(limit);
        return ResponseEntity.ok(classifications);
    }

    @GetMapping("/emergency-alerts")
    public ResponseEntity<List<SoundClassification>> getEmergencyAlerts(
            @RequestParam(defaultValue = "24") int hours) {
        List<SoundClassification> emergencyAlerts = 
            classificationService.getEmergencyAlerts(hours);
        return ResponseEntity.ok(emergencyAlerts);
    }

    @PostMapping("/start-monitoring")
    public ResponseEntity<String> startRealTimeMonitoring() {
        audioProcessingService.startRealTimeMonitoring();
        return ResponseEntity.ok("Real-time monitoring started");
    }

    @PostMapping("/stop-monitoring") 
    public ResponseEntity<String> stopRealTimeMonitoring() {
        audioProcessingService.stopRealTimeMonitoring();
        return ResponseEntity.ok("Real-time monitoring stopped");
    }
}
