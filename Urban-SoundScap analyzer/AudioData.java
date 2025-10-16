
package com.urbansound.model;

/**
 * Model class for audio data and features
 */
public class AudioData {
    private double[] samples;
    private double amplitude;
    private double[] spectralFeatures;
    private long timestamp;
    private int sampleRate;
    private int channels;

    public AudioData(double[] samples, double amplitude, double[] spectralFeatures, long timestamp) {
        this.samples = samples;
        this.amplitude = amplitude;
        this.spectralFeatures = spectralFeatures;
        this.timestamp = timestamp;
        this.sampleRate = 44100; // Default
        this.channels = 1; // Mono
    }

    public double getNormalizedSample() {
        // Return the latest sample for waveform display
        if (samples != null && samples.length > 0) {
            return samples[samples.length - 1];
        }
        return 0.0;
    }

    // Getters and setters
    public double[] getSamples() { return samples; }
    public void setSamples(double[] samples) { this.samples = samples; }

    public double getAmplitude() { return amplitude; }
    public void setAmplitude(double amplitude) { this.amplitude = amplitude; }

    public double[] getSpectralFeatures() { return spectralFeatures; }
    public void setSpectralFeatures(double[] spectralFeatures) { this.spectralFeatures = spectralFeatures; }

    public long getTimestamp() { return timestamp; }
    public void setTimestamp(long timestamp) { this.timestamp = timestamp; }

    public int getSampleRate() { return sampleRate; }
    public void setSampleRate(int sampleRate) { this.sampleRate = sampleRate; }

    public int getChannels() { return channels; }
    public void setChannels(int channels) { this.channels = channels; }
}
