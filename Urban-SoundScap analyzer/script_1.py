# Create comprehensive Java Swing frontend code structure
frontend_code = {
    "MainFrame.java": """
package com.urbansound.frontend;

import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

/**
 * Main application frame for Urban Soundscape Analyzer
 * Implements the primary GUI interface using Java Swing
 */
public class MainFrame extends JFrame {
    private SoundDisplayPanel soundDisplayPanel;
    private AlertPanel alertPanel;
    private ControlPanel controlPanel;
    private StatusPanel statusPanel;
    private ClassificationPanel classificationPanel;
    
    private AudioProcessingService audioService;
    private boolean isMonitoring = false;
    
    public MainFrame() {
        initializeComponents();
        setupLayout();
        setupEventHandlers();
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setTitle("Urban Soundscape Analyzer for Public Safety");
        setSize(1200, 800);
        setLocationRelativeTo(null);
    }
    
    private void initializeComponents() {
        audioService = new AudioProcessingService();
        
        soundDisplayPanel = new SoundDisplayPanel();
        alertPanel = new AlertPanel();
        controlPanel = new ControlPanel();
        statusPanel = new StatusPanel();
        classificationPanel = new ClassificationPanel();
    }
    
    private void setupLayout() {
        setLayout(new BorderLayout());
        
        // Create main content panel
        JPanel mainPanel = new JPanel(new BorderLayout());
        
        // Top panel with controls
        JPanel topPanel = new JPanel(new FlowLayout());
        topPanel.add(controlPanel);
        topPanel.add(statusPanel);
        
        // Center panel with sound visualization
        JPanel centerPanel = new JPanel(new BorderLayout());
        centerPanel.add(soundDisplayPanel, BorderLayout.CENTER);
        centerPanel.add(classificationPanel, BorderLayout.SOUTH);
        
        // Add alert panel at top
        mainPanel.add(alertPanel, BorderLayout.NORTH);
        mainPanel.add(topPanel, BorderLayout.NORTH);
        mainPanel.add(centerPanel, BorderLayout.CENTER);
        
        add(mainPanel);
        
        // Setup menu bar
        setJMenuBar(createMenuBar());
    }
    
    private JMenuBar createMenuBar() {
        JMenuBar menuBar = new JMenuBar();
        
        JMenu fileMenu = new JMenu("File");
        JMenuItem uploadItem = new JMenuItem("Upload Audio File");
        JMenuItem exportItem = new JMenuItem("Export Results");
        JMenuItem exitItem = new JMenuItem("Exit");
        
        fileMenu.add(uploadItem);
        fileMenu.add(exportItem);
        fileMenu.addSeparator();
        fileMenu.add(exitItem);
        
        JMenu settingsMenu = new JMenu("Settings");
        JMenuItem audioSettings = new JMenuItem("Audio Settings");
        JMenuItem alertSettings = new JMenuItem("Alert Settings");
        JMenuItem awsSettings = new JMenuItem("AWS Configuration");
        
        settingsMenu.add(audioSettings);
        settingsMenu.add(alertSettings);
        settingsMenu.add(awsSettings);
        
        JMenu helpMenu = new JMenu("Help");
        JMenuItem aboutItem = new JMenuItem("About");
        helpMenu.add(aboutItem);
        
        menuBar.add(fileMenu);
        menuBar.add(settingsMenu);
        menuBar.add(helpMenu);
        
        return menuBar;
    }
    
    private void setupEventHandlers() {
        controlPanel.addStartListener(e -> startMonitoring());
        controlPanel.addStopListener(e -> stopMonitoring());
        controlPanel.addUploadListener(e -> uploadAudioFile());
    }
    
    private void startMonitoring() {
        if (!isMonitoring) {
            isMonitoring = true;
            audioService.startRealTimeProcessing();
            soundDisplayPanel.startVisualization();
            statusPanel.updateStatus("Monitoring Active", Color.GREEN);
            controlPanel.setMonitoringState(true);
            
            // Start background thread for audio processing
            new Thread(() -> {
                while (isMonitoring) {
                    processAudioData();
                    try {
                        Thread.sleep(100); // Process every 100ms
                    } catch (InterruptedException e) {
                        break;
                    }
                }
            }).start();
        }
    }
    
    private void stopMonitoring() {
        if (isMonitoring) {
            isMonitoring = false;
            audioService.stopRealTimeProcessing();
            soundDisplayPanel.stopVisualization();
            statusPanel.updateStatus("Monitoring Stopped", Color.ORANGE);
            controlPanel.setMonitoringState(false);
        }
    }
    
    private void uploadAudioFile() {
        JFileChooser fileChooser = new JFileChooser();
        fileChooser.setFileFilter(new javax.swing.filechooser.FileFilter() {
            @Override
            public boolean accept(java.io.File f) {
                return f.isDirectory() || 
                       f.getName().toLowerCase().endsWith(".wav") ||
                       f.getName().toLowerCase().endsWith(".mp3") ||
                       f.getName().toLowerCase().endsWith(".mp4");
            }
            
            @Override
            public String getDescription() {
                return "Audio Files (*.wav, *.mp3, *.mp4)";
            }
        });
        
        if (fileChooser.showOpenDialog(this) == JFileChooser.APPROVE_OPTION) {
            java.io.File file = fileChooser.getSelectedFile();
            processUploadedFile(file);
        }
    }
    
    private void processUploadedFile(java.io.File file) {
        // Process uploaded audio file
        SwingUtilities.invokeLater(() -> {
            statusPanel.updateStatus("Processing " + file.getName(), Color.BLUE);
        });
        
        // Background processing
        new Thread(() -> {
            try {
                SoundClassification result = audioService.classifyAudioFile(file);
                
                SwingUtilities.invokeLater(() -> {
                    classificationPanel.addClassification(result);
                    if (result.isEmergency()) {
                        alertPanel.showEmergencyAlert(result);
                    }
                    statusPanel.updateStatus("File processed successfully", Color.GREEN);
                });
            } catch (Exception e) {
                SwingUtilities.invokeLater(() -> {
                    statusPanel.updateStatus("Error processing file", Color.RED);
                    JOptionPane.showMessageDialog(this, 
                        "Error processing audio file: " + e.getMessage(),
                        "Processing Error", 
                        JOptionPane.ERROR_MESSAGE);
                });
            }
        }).start();
    }
    
    private void processAudioData() {
        if (audioService.hasNewData()) {
            AudioData audioData = audioService.getLatestAudioData();
            SoundClassification classification = audioService.classify(audioData);
            
            SwingUtilities.invokeLater(() -> {
                soundDisplayPanel.updateDisplay(audioData);
                classificationPanel.addClassification(classification);
                
                if (classification.isEmergency()) {
                    alertPanel.showEmergencyAlert(classification);
                    // Send alert to emergency services
                    sendEmergencyAlert(classification);
                }
            });
        }
    }
    
    private void sendEmergencyAlert(SoundClassification classification) {
        // Integration with AWS SNS for emergency notifications
        try {
            EmergencyNotificationService.sendAlert(
                classification.getSoundClass(),
                classification.getConfidence(),
                classification.getLocation(),
                System.currentTimeMillis()
            );
        } catch (Exception e) {
            System.err.println("Failed to send emergency alert: " + e.getMessage());
        }
    }
    
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            try {
                UIManager.setLookAndFeel(UIManager.getSystemLookAndFeel());
            } catch (Exception e) {
                e.printStackTrace();
            }
            
            new MainFrame().setVisible(true);
        });
    }
}
""",
    
    "SoundDisplayPanel.java": """
package com.urbansound.frontend;

import javax.swing.*;
import java.awt.*;
import java.util.ArrayList;
import java.util.List;

/**
 * Panel for displaying real-time audio waveform visualization
 */
public class SoundDisplayPanel extends JPanel {
    private List<Double> waveformData;
    private Timer animationTimer;
    private double currentAmplitude = 0.0;
    private String currentClassification = "Initializing...";
    private double confidence = 0.0;
    
    public SoundDisplayPanel() {
        waveformData = new ArrayList<>();
        setPreferredSize(new Dimension(800, 300));
        setBackground(Color.BLACK);
        
        // Initialize animation timer
        animationTimer = new Timer(50, e -> repaint());
    }
    
    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);
        Graphics2D g2d = (Graphics2D) g;
        g2d.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        
        drawWaveform(g2d);
        drawClassificationInfo(g2d);
        drawFrequencySpectrum(g2d);
    }
    
    private void drawWaveform(Graphics2D g2d) {
        int width = getWidth();
        int height = getHeight();
        int centerY = height / 2;
        
        // Draw grid
        g2d.setColor(new Color(0, 100, 0, 100));
        for (int i = 0; i < width; i += 50) {
            g2d.drawLine(i, 0, i, height);
        }
        for (int i = 0; i < height; i += 25) {
            g2d.drawLine(0, i, width, i);
        }
        
        // Draw center line
        g2d.setColor(Color.GREEN);
        g2d.drawLine(0, centerY, width, centerY);
        
        // Draw waveform
        if (waveformData.size() > 1) {
            g2d.setColor(Color.CYAN);
            g2d.setStroke(new BasicStroke(2.0f));
            
            for (int i = 1; i < waveformData.size() && i < width; i++) {
                int x1 = i - 1;
                int x2 = i;
                int y1 = centerY + (int) (waveformData.get(i - 1) * centerY * 0.8);
                int y2 = centerY + (int) (waveformData.get(i) * centerY * 0.8);
                
                g2d.drawLine(x1, y1, x2, y2);
            }
        }
        
        // Draw amplitude indicator
        g2d.setColor(Color.YELLOW);
        int amplitudeHeight = (int) (currentAmplitude * centerY * 0.9);
        g2d.fillRect(width - 50, centerY - amplitudeHeight, 20, amplitudeHeight * 2);
    }
    
    private void drawClassificationInfo(Graphics2D g2d) {
        g2d.setColor(Color.WHITE);
        g2d.setFont(new Font("Arial", Font.BOLD, 16));
        
        String classText = "Current: " + currentClassification;
        String confText = String.format("Confidence: %.1f%%", confidence);
        
        g2d.drawString(classText, 10, 25);
        g2d.drawString(confText, 10, 45);
        
        // Draw confidence bar
        int barWidth = 200;
        int barHeight = 10;
        int barX = 10;
        int barY = 55;
        
        g2d.setColor(Color.DARK_GRAY);
        g2d.fillRect(barX, barY, barWidth, barHeight);
        
        // Confidence level color coding
        Color confColor = confidence > 80 ? Color.GREEN :
                         confidence > 60 ? Color.YELLOW : Color.RED;
        g2d.setColor(confColor);
        g2d.fillRect(barX, barY, (int) (barWidth * confidence / 100), barHeight);
    }
    
    private void drawFrequencySpectrum(Graphics2D g2d) {
        int spectrumWidth = 200;
        int spectrumHeight = 100;
        int spectrumX = getWidth() - spectrumWidth - 10;
        int spectrumY = getHeight() - spectrumHeight - 10;
        
        g2d.setColor(new Color(50, 50, 50, 150));
        g2d.fillRect(spectrumX, spectrumY, spectrumWidth, spectrumHeight);
        
        g2d.setColor(Color.WHITE);
        g2d.drawRect(spectrumX, spectrumY, spectrumWidth, spectrumHeight);
        
        // Draw frequency bars (simulated)
        g2d.setColor(Color.BLUE);
        for (int i = 0; i < 20; i++) {
            int barHeight = (int) (Math.random() * spectrumHeight * currentAmplitude);
            int barX = spectrumX + i * (spectrumWidth / 20);
            int barY = spectrumY + spectrumHeight - barHeight;
            g2d.fillRect(barX, barY, 8, barHeight);
        }
    }
    
    public void updateDisplay(AudioData audioData) {
        this.currentAmplitude = audioData.getAmplitude();
        
        // Add new waveform point
        waveformData.add(audioData.getNormalizedSample());
        
        // Keep only recent data points
        if (waveformData.size() > getWidth()) {
            waveformData.remove(0);
        }
        
        repaint();
    }
    
    public void updateClassification(String classification, double confidence) {
        this.currentClassification = classification;
        this.confidence = confidence;
        repaint();
    }
    
    public void startVisualization() {
        animationTimer.start();
    }
    
    public void stopVisualization() {
        animationTimer.stop();
        waveformData.clear();
        currentAmplitude = 0.0;
        currentClassification = "Stopped";
        confidence = 0.0;
        repaint();
    }
}
""",

    "ControlPanel.java": """
package com.urbansound.frontend;

import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionListener;

/**
 * Control panel for start/stop monitoring and file upload
 */
public class ControlPanel extends JPanel {
    private JButton startButton;
    private JButton stopButton;
    private JButton uploadButton;
    private JButton settingsButton;
    private JLabel statusLabel;
    
    public ControlPanel() {
        initializeComponents();
        setupLayout();
    }
    
    private void initializeComponents() {
        startButton = new JButton("Start Monitoring");
        stopButton = new JButton("Stop Monitoring");
        uploadButton = new JButton("Upload Audio");
        settingsButton = new JButton("Settings");
        statusLabel = new JLabel("Ready");
        
        // Style buttons
        styleButton(startButton, new Color(34, 197, 94)); // Green
        styleButton(stopButton, new Color(239, 68, 68));  // Red
        styleButton(uploadButton, new Color(59, 130, 246)); // Blue
        styleButton(settingsButton, new Color(107, 114, 128)); // Gray
        
        // Initially disable stop button
        stopButton.setEnabled(false);
    }
    
    private void styleButton(JButton button, Color backgroundColor) {
        button.setBackground(backgroundColor);
        button.setForeground(Color.WHITE);
        button.setFocusPainted(false);
        button.setBorderPainted(false);
        button.setPreferredSize(new Dimension(140, 35));
        button.setFont(new Font("Arial", Font.BOLD, 12));
    }
    
    private void setupLayout() {
        setLayout(new FlowLayout(FlowLayout.LEFT, 10, 5));
        setBorder(BorderFactory.createTitledBorder("Controls"));
        
        add(startButton);
        add(stopButton);
        add(uploadButton);
        add(settingsButton);
        add(Box.createHorizontalStrut(20));
        add(new JLabel("Status:"));
        add(statusLabel);
    }
    
    public void addStartListener(ActionListener listener) {
        startButton.addActionListener(listener);
    }
    
    public void addStopListener(ActionListener listener) {
        stopButton.addActionListener(listener);
    }
    
    public void addUploadListener(ActionListener listener) {
        uploadButton.addActionListener(listener);
    }
    
    public void addSettingsListener(ActionListener listener) {
        settingsButton.addActionListener(listener);
    }
    
    public void setMonitoringState(boolean isMonitoring) {
        startButton.setEnabled(!isMonitoring);
        stopButton.setEnabled(isMonitoring);
        
        if (isMonitoring) {
            statusLabel.setText("Monitoring Active");
            statusLabel.setForeground(Color.GREEN);
        } else {
            statusLabel.setText("Monitoring Stopped");
            statusLabel.setForeground(Color.RED);
        }
    }
}
"""
}

# Create Spring Boot backend code structure
backend_code = {
    "SoundAnalysisController.java": """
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
""",

    "AudioProcessingService.java": """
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
""",

    "SoundClassificationService.java": """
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
"""
}

# Create AWS configuration and deployment files
aws_config = {
    "application.yml": """
server:
  port: 8080

spring:
  application:
    name: urban-soundscape-analyzer
  servlet:
    multipart:
      max-file-size: 50MB
      max-request-size: 50MB

# AWS Configuration
aws:
  region: us-east-1
  s3:
    bucket-name: urban-sound-analyzer-bucket
  dynamodb:
    table-name: sound-classifications
  sns:
    emergency-topic-arn: arn:aws:sns:us-east-1:123456789012:emergency-alerts
  lambda:
    function-name: sound-classifier-function

# Audio Processing Configuration
audio:
  processing:
    sample-rate: 44100
    buffer-size: 4096
    classification-interval: 1000 # milliseconds
    
# Emergency Alert Configuration
alerts:
  confidence-threshold: 0.80
  emergency-contacts:
    - service: "Police"
      phone: "911"
      email: "dispatch@police.gov"
    - service: "Fire Department"
      phone: "911" 
      email: "fire@emergency.gov"
""",

    "CloudFormation-template.yml": """
AWSTemplateFormatVersion: '2010-09-09'
Description: 'Urban Soundscape Analyzer - AWS Infrastructure'

Parameters:
  BucketName:
    Type: String
    Default: urban-sound-analyzer-bucket
    Description: S3 bucket for audio files
  
  TableName:
    Type: String
    Default: sound-classifications
    Description: DynamoDB table for classification results

Resources:
  # S3 Bucket for audio files
  AudioFilesBucket:
    Type: AWS::S3::Bucket
    Properties:
      BucketName: !Ref BucketName
      VersioningConfiguration:
        Status: Enabled
      PublicAccessBlockConfiguration:
        BlockPublicAcls: true
        BlockPublicPolicy: true
        IgnorePublicAcls: true
        RestrictPublicBuckets: true
      
  # DynamoDB Table for classification results
  ClassificationTable:
    Type: AWS::DynamoDB::Table
    Properties:
      TableName: !Ref TableName
      BillingMode: PAY_PER_REQUEST
      AttributeDefinitions:
        - AttributeName: id
          AttributeType: S
        - AttributeName: timestamp
          AttributeType: N
      KeySchema:
        - AttributeName: id
          KeyType: HASH
        - AttributeName: timestamp
          KeyType: RANGE
      GlobalSecondaryIndexes:
        - IndexName: TimestampIndex
          KeySchema:
            - AttributeName: timestamp
              KeyType: HASH
          Projection:
            ProjectionType: ALL
            
  # Lambda function for audio processing
  AudioProcessingFunction:
    Type: AWS::Lambda::Function
    Properties:
      FunctionName: sound-classifier-function
      Runtime: python3.9
      Handler: lambda_function.lambda_handler
      Role: !GetAtt LambdaExecutionRole.Arn
      Code:
        ZipFile: |
          import json
          import boto3
          import base64
          
          def lambda_handler(event, context):
              # Audio classification logic here
              # This would integrate with ML model
              
              classification_result = {
                  'soundClass': 'Normal Traffic',
                  'confidence': 0.85,
                  'timestamp': int(time.time() * 1000),
                  'isEmergency': False
              }
              
              return {
                  'statusCode': 200,
                  'body': json.dumps(classification_result)
              }
      Environment:
        Variables:
          BUCKET_NAME: !Ref AudioFilesBucket
          TABLE_NAME: !Ref ClassificationTable
          
  # IAM Role for Lambda
  LambdaExecutionRole:
    Type: AWS::IAM::Role
    Properties:
      AssumeRolePolicyDocument:
        Version: '2012-10-17'
        Statement:
          - Effect: Allow
            Principal:
              Service: lambda.amazonaws.com
            Action: sts:AssumeRole
      ManagedPolicyArns:
        - arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
      Policies:
        - PolicyName: S3Access
          PolicyDocument:
            Version: '2012-10-17'
            Statement:
              - Effect: Allow
                Action:
                  - s3:GetObject
                  - s3:PutObject
                Resource: !Sub "${AudioFilesBucket}/*"
        - PolicyName: DynamoDBAccess
          PolicyDocument:
            Version: '2012-10-17'
            Statement:
              - Effect: Allow
                Action:
                  - dynamodb:PutItem
                  - dynamodb:Query
                  - dynamodb:Scan
                Resource: !GetAtt ClassificationTable.Arn
                
  # SNS Topic for emergency alerts
  EmergencyAlertTopic:
    Type: AWS::SNS::Topic
    Properties:
      TopicName: emergency-alerts
      DisplayName: Emergency Sound Detection Alerts

Outputs:
  BucketName:
    Description: S3 Bucket for audio files
    Value: !Ref AudioFilesBucket
    
  TableName:
    Description: DynamoDB table for classifications
    Value: !Ref ClassificationTable
    
  LambdaFunctionArn:
    Description: Lambda function ARN
    Value: !GetAtt AudioProcessingFunction.Arn
    
  SNSTopicArn:
    Description: SNS topic for emergency alerts
    Value: !Ref EmergencyAlertTopic
"""
}

# Save all code files
import os
os.makedirs('frontend', exist_ok=True)
os.makedirs('backend', exist_ok=True)
os.makedirs('aws-config', exist_ok=True)

# Save frontend code
for filename, content in frontend_code.items():
    with open(f'frontend/{filename}', 'w') as f:
        f.write(content)

# Save backend code  
for filename, content in backend_code.items():
    with open(f'backend/{filename}', 'w') as f:
        f.write(content)

# Save AWS configuration
for filename, content in aws_config.items():
    with open(f'aws-config/{filename}', 'w') as f:
        f.write(content)

print("✅ Complete Java project code generated!")
print("\n📁 Project Structure:")
print("├── frontend/")
for file in frontend_code.keys():
    print(f"│   ├── {file}")
print("├── backend/")
for file in backend_code.keys():
    print(f"│   ├── {file}")
print("├── aws-config/")
for file in aws_config.keys():
    print(f"│   ├── {file}")
print("└── project_analysis.json")

print(f"\n🔍 Total files generated: {len(frontend_code) + len(backend_code) + len(aws_config) + 1}")