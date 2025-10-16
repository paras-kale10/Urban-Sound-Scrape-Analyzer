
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
