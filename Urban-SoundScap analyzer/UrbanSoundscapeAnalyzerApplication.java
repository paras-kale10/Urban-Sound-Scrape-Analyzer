
package com.urbansound;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;

/**
 * Main Spring Boot application class
 */
@SpringBootApplication
@EnableScheduling
public class UrbanSoundscapeAnalyzerApplication {

    public static void main(String[] args) {
        // Configure system properties for audio
        System.setProperty("java.awt.headless", "false");

        SpringApplication.run(UrbanSoundscapeAnalyzerApplication.class, args);

        System.out.println("=".repeat(60));
        System.out.println("🎵 Urban Soundscape Analyzer Started");
        System.out.println("📡 Backend API: http://localhost:8080");
        System.out.println("🖥️  Frontend: Run MainFrame.java");
        System.out.println("📚 Documentation: /docs");
        System.out.println("=".repeat(60));
    }
}
