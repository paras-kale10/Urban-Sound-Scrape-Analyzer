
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
