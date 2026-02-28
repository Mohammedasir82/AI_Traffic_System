package com.civiceye.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
public class Violation {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String type;

    private LocalDateTime timestamp = LocalDateTime.now();

    // 🔥 NEW FIELD (Plate image filename)
    private String imagePath;

    @ManyToOne
    @JoinColumn(name = "driver_id")
    private Driver driver;

    // ================= GETTERS =================

    public Long getId() {
        return id;
    }

    public String getType() {
        return type;
    }

    public LocalDateTime getTimestamp() {
        return timestamp;
    }

    public String getImagePath() {   // 🔥 NEW GETTER
        return imagePath;
    }

    public Driver getDriver() {
        return driver;
    }

    // ================= SETTERS =================

    public void setType(String type) {
        this.type = type;
    }

    public void setImagePath(String imagePath) {   // 🔥 NEW SETTER
        this.imagePath = imagePath;
    }

    public void setDriver(Driver driver) {
        this.driver = driver;
    }
}