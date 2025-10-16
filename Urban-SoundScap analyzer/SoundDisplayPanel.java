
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
