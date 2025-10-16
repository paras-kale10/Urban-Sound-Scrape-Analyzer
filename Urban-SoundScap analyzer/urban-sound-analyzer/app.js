// Urban Soundscape Analyzer Application
class UrbanSoundscapeAnalyzer {
    constructor() {
        this.isMonitoring = false;
        this.waveformCanvas = null;
        this.waveformContext = null;
        this.animationId = null;
        this.currentClassificationIndex = 0;
        this.monitoringInterval = null;
        
        // Sample data from the provided JSON
        this.sampleClassifications = [
            {
                timestamp: "2025-10-12 23:15:32",
                sound_class: "Emergency Siren",
                confidence: 94.2,
                alert_status: "EMERGENCY",
                location: "University Bulding"
            },
            {
                timestamp: "2025-10-12 23:14:18",
                sound_class: "Car Crash",
                confidence: 89.7,
                alert_status: "EMERGENCY",
                location: "Java"
            },
            {
                timestamp: "2025-10-12 23:13:45",
                sound_class: "Normal Traffic",
                confidence: 76.3,
                alert_status: "NORMAL",
                location: "Tp Ganesh Auditorium"
            },
            {
                timestamp: "2025-10-12 23:12:22",
                sound_class: "Crowd Noise",
                confidence: 82.1,
                alert_status: "NORMAL",
                location: "Oori Boys Hostel"
            },
            {
                timestamp: "2025-10-12 23:11:08",
                sound_class: "Gunshot",
                confidence: 91.8,
                alert_status: "EMERGENCY",
                location: "SRM golbal Hospital"
            }
        ];
        
        this.awsServices = [
            {
                service: "AWS Lambda",
                status: "Connected",
                last_update: "2025-10-12 23:15:30"
            },
            {
                service: "Amazon S3",
                status: "Connected",
                last_update: "2025-10-12 23:15:28"
            },
            {
                service: "Amazon DynamoDB",
                status: "Connected",
                last_update: "2025-10-12 23:15:25"
            }
        ];
        
        this.systemMetrics = {
            uptime: "7 days, 14 hours",
            total_classifications: 15847,
            emergency_detections: 23,
            accuracy_rate: "94.2%",
            processing_latency: "0.3s"
        };
        
        this.emergencyContacts = [
            {
                service: "Police Department",
                phone: "100",
                email: "dispatch@police.gov"
            },
            {
                service: "Fire Department",
                phone: "101",
                email: "emergency@fire.gov"
            },
            {
                service: "Emergency Medical",
                phone: "112",
                email: "dispatch@ems.gov"
            }
        ];
        
        this.alertHistory = [];
        this.classificationHistory = [];
        
        this.init();
    }
    
    init() {
        this.setupWaveform();
        this.updateCurrentTime();
        this.populateEmergencyContacts();
        this.populateAWSStatus();
        this.populateSystemMetrics();
        this.populateClassificationHistory();
        this.setupEventListeners();
        
        // Update time every second
        setInterval(() => this.updateCurrentTime(), 1000);
    }
    
    setupWaveform() {
        this.waveformCanvas = document.getElementById('waveform');
        this.waveformContext = this.waveformCanvas.getContext('2d');
        this.drawStaticWaveform();
    }
    
    drawStaticWaveform() {
        const ctx = this.waveformContext;
        const canvas = this.waveformCanvas;
        
        ctx.fillStyle = '#000';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        ctx.strokeStyle = '#00ff88';
        ctx.lineWidth = 2;
        ctx.beginPath();
        
        const centerY = canvas.height / 2;
        const amplitude = 20;
        
        for (let x = 0; x < canvas.width; x++) {
            const y = centerY + Math.sin(x * 0.1) * amplitude * 0.3;
            if (x === 0) {
                ctx.moveTo(x, y);
            } else {
                ctx.lineTo(x, y);
            }
        }
        
        ctx.stroke();
    }
    
    drawAnimatedWaveform() {
        const ctx = this.waveformContext;
        const canvas = this.waveformCanvas;
        
        ctx.fillStyle = '#000';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        ctx.strokeStyle = '#00ff88';
        ctx.lineWidth = 2;
        ctx.beginPath();
        
        const centerY = canvas.height / 2;
        const amplitude = 30;
        const time = Date.now() * 0.01;
        
        for (let x = 0; x < canvas.width; x++) {
            const frequency = 0.02 + Math.sin(time * 0.001) * 0.01;
            const y = centerY + Math.sin(x * frequency + time) * amplitude * (0.5 + Math.sin(time * 0.003) * 0.3);
            
            if (x === 0) {
                ctx.moveTo(x, y);
            } else {
                ctx.lineTo(x, y);
            }
        }
        
        ctx.stroke();
        
        if (this.isMonitoring) {
            this.animationId = requestAnimationFrame(() => this.drawAnimatedWaveform());
        }
    }
    
    updateCurrentTime() {
        const now = new Date();
        const timeString = now.toLocaleString('en-US', {
            year: 'numeric',
            month: '2-digit',
            day: '2-digit',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit',
            hour12: false
        });
        document.getElementById('current-time').textContent = timeString;
    }
    
    populateEmergencyContacts() {
        const container = document.getElementById('emergency-contacts');
        container.innerHTML = '';
        
        this.emergencyContacts.forEach(contact => {
            const contactDiv = document.createElement('div');
            contactDiv.className = 'contact-item';
            contactDiv.innerHTML = `
                <span class="contact-name">${contact.service}</span>
                <span class="contact-phone">${contact.phone}</span>
            `;
            container.appendChild(contactDiv);
        });
    }
    
    populateAWSStatus() {
        const container = document.getElementById('aws-status');
        container.innerHTML = '';
        
        this.awsServices.forEach(service => {
            const serviceDiv = document.createElement('div');
            serviceDiv.className = 'service-item';
            serviceDiv.innerHTML = `
                <span class="service-name">${service.service}</span>
                <div class="service-status-indicator">
                    <div class="service-dot"></div>
                    <span class="service-status-text">${service.status}</span>
                </div>
            `;
            container.appendChild(serviceDiv);
        });
    }
    
    populateSystemMetrics() {
        const container = document.getElementById('system-metrics');
        container.innerHTML = `
            <div class="metric-item">
                <span class="metric-value">${this.systemMetrics.uptime}</span>
                <span class="metric-label">Uptime</span>
            </div>
            <div class="metric-item">
                <span class="metric-value">${this.systemMetrics.total_classifications.toLocaleString()}</span>
                <span class="metric-label">Classifications</span>
            </div>
            <div class="metric-item">
                <span class="metric-value">${this.systemMetrics.emergency_detections}</span>
                <span class="metric-label">Emergencies</span>
            </div>
            <div class="metric-item">
                <span class="metric-value">${this.systemMetrics.accuracy_rate}</span>
                <span class="metric-label">Accuracy</span>
            </div>
        `;
    }
    
    populateClassificationHistory() {
        const tbody = document.getElementById('results-tbody');
        tbody.innerHTML = '';
        
        // Show sample data first, then add new classifications as they come in
        const allClassifications = [...this.sampleClassifications, ...this.classificationHistory];
        
        allClassifications.forEach(classification => {
            const row = document.createElement('tr');
            const statusClass = classification.alert_status === 'EMERGENCY' ? 'status-emergency' : 'status-normal';
            
            row.innerHTML = `
                <td>${classification.timestamp}</td>
                <td>${classification.sound_class}</td>
                <td>${classification.confidence}%</td>
                <td>${classification.location}</td>
                <td><span class="status-badge ${statusClass}">${classification.alert_status}</span></td>
            `;
            tbody.appendChild(row);
        });
    }
    
    updateCurrentClassification() {
        const classification = this.sampleClassifications[this.currentClassificationIndex];
        
        document.getElementById('current-class').textContent = classification.sound_class;
        document.getElementById('current-confidence').textContent = `${classification.confidence}%`;
        
        // Update confidence badge color
        const confidenceElement = document.getElementById('current-confidence');
        if (classification.alert_status === 'EMERGENCY') {
            confidenceElement.style.backgroundColor = 'var(--color-error)';
        } else {
            confidenceElement.style.backgroundColor = 'var(--color-success)';
        }
        
        // Show emergency banner for emergency sounds
        if (classification.alert_status === 'EMERGENCY') {
            this.showEmergencyAlert(classification);
            this.addToAlertHistory(classification);
        }
        
        // Add to classification history
        const newClassification = {
            ...classification,
            timestamp: new Date().toLocaleString('en-US', {
                year: 'numeric',
                month: '2-digit',
                day: '2-digit',
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit',
                hour12: false
            })
        };
        
        this.classificationHistory.unshift(newClassification);
        this.populateClassificationHistory();
        
        // Move to next classification
        this.currentClassificationIndex = (this.currentClassificationIndex + 1) % this.sampleClassifications.length;
    }
    
    showEmergencyAlert(classification) {
        const banner = document.getElementById('emergency-banner');
        const message = document.getElementById('emergency-message');
        
        message.textContent = `EMERGENCY DETECTED: ${classification.sound_class} - Confidence ${classification.confidence}% - ${classification.location}`;
        banner.classList.remove('hidden');
        
        // Auto-hide after 10 seconds
        setTimeout(() => {
            banner.classList.add('hidden');
        }, 10000);
    }
    
    addToAlertHistory(classification) {
        const alertItem = {
            time: new Date().toLocaleString(),
            text: `${classification.sound_class} detected at ${classification.location} (${classification.confidence}% confidence)`
        };
        
        this.alertHistory.unshift(alertItem);
        
        // Keep only last 10 alerts
        if (this.alertHistory.length > 10) {
            this.alertHistory = this.alertHistory.slice(0, 10);
        }
        
        this.updateAlertHistory();
    }
    
    updateAlertHistory() {
        const container = document.getElementById('alert-history');
        container.innerHTML = '';
        
        if (this.alertHistory.length === 0) {
            container.innerHTML = '<p style="color: var(--color-text-secondary); font-style: italic;">No recent alerts</p>';
            return;
        }
        
        this.alertHistory.forEach(alert => {
            const alertDiv = document.createElement('div');
            alertDiv.className = 'alert-item';
            alertDiv.innerHTML = `
                <div class="alert-time">${alert.time}</div>
                <div class="alert-text">${alert.text}</div>
            `;
            container.appendChild(alertDiv);
        });
    }
    
    setupEventListeners() {
        // Settings modal range inputs
        const sensitivitySlider = document.getElementById('sensitivity');
        const thresholdSlider = document.getElementById('alert-threshold');
        
        if (sensitivitySlider) {
            sensitivitySlider.addEventListener('input', (e) => {
                document.getElementById('sensitivity-value').textContent = e.target.value + '%';
            });
        }
        
        if (thresholdSlider) {
            thresholdSlider.addEventListener('input', (e) => {
                document.getElementById('threshold-value').textContent = e.target.value + '%';
            });
        }
        
        // File upload
        const fileInput = document.getElementById('audio-file');
        if (fileInput) {
            fileInput.addEventListener('change', (e) => {
                const file = e.target.files[0];
                if (file) {
                    document.querySelector('.upload-area p').textContent = `Selected: ${file.name}`;
                }
            });
        }
    }
}

// Global functions for button clicks
function startMonitoring() {
    const app = window.soundscapeApp;
    app.isMonitoring = true;
    
    // Update button states
    document.getElementById('start-monitoring').disabled = true;
    document.getElementById('stop-monitoring').disabled = false;
    
    // Update status indicator
    const statusDot = document.querySelector('#monitoring-status .status-dot');
    const statusText = document.querySelector('#monitoring-status span');
    statusDot.classList.remove('inactive');
    statusDot.classList.add('active');
    statusText.textContent = 'Monitoring Active';
    
    // Start waveform animation
    app.drawAnimatedWaveform();
    
    // Update classification every 3 seconds
    app.monitoringInterval = setInterval(() => {
        app.updateCurrentClassification();
    }, 3000);
    
    // Update initial classification immediately
    app.updateCurrentClassification();
}

function stopMonitoring() {
    const app = window.soundscapeApp;
    app.isMonitoring = false;
    
    // Update button states
    document.getElementById('start-monitoring').disabled = false;
    document.getElementById('stop-monitoring').disabled = true;
    
    // Update status indicator
    const statusDot = document.querySelector('#monitoring-status .status-dot');
    const statusText = document.querySelector('#monitoring-status span');
    statusDot.classList.remove('active');
    statusDot.classList.add('inactive');
    statusText.textContent = 'Monitoring Inactive';
    
    // Stop animations and intervals
    if (app.animationId) {
        cancelAnimationFrame(app.animationId);
    }
    
    if (app.monitoringInterval) {
        clearInterval(app.monitoringInterval);
    }
    
    // Draw static waveform
    app.drawStaticWaveform();
    
    // Hide emergency banner
    document.getElementById('emergency-banner').classList.add('hidden');
}

function uploadAudioFile() {
    document.getElementById('upload-modal').classList.remove('hidden');
}

function closeUploadModal() {
    document.getElementById('upload-modal').classList.add('hidden');
}

function processUploadedFile() {
    const fileInput = document.getElementById('audio-file');
    if (fileInput.files[0]) {
        alert(`Processing file: ${fileInput.files[0].name}\n\nThis would normally upload and analyze the audio file through the AWS Lambda service.`);
        closeUploadModal();
    } else {
        alert('Please select an audio file first.');
    }
}

function clearResults() {
    const app = window.soundscapeApp;
    app.classificationHistory = [];
    app.populateClassificationHistory();
}

function openSettings() {
    document.getElementById('settings-modal').classList.remove('hidden');
}

function closeSettings() {
    document.getElementById('settings-modal').classList.add('hidden');
}

function saveSettings() {
    const sensitivity = document.getElementById('sensitivity').value;
    const threshold = document.getElementById('alert-threshold').value;
    const audioSource = document.getElementById('audio-source').value;
    
    alert(`Settings saved:\nSensitivity: ${sensitivity}%\nAlert Threshold: ${threshold}%\nAudio Source: ${audioSource}`);
    closeSettings();
}

function refreshStatus() {
    const app = window.soundscapeApp;
    app.populateAWSStatus();
    app.populateSystemMetrics();
    
    // Show brief refresh indication
    const btn = event.target;
    const originalText = btn.textContent;
    btn.textContent = 'Refreshing...';
    btn.disabled = true;
    
    setTimeout(() => {
        btn.textContent = originalText;
        btn.disabled = false;
    }, 1000);
}

function closeEmergencyAlert() {
    document.getElementById('emergency-banner').classList.add('hidden');
}

// Initialize the application when the page loads
window.addEventListener('DOMContentLoaded', () => {
    window.soundscapeApp = new UrbanSoundscapeAnalyzer();
});