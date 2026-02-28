package com.civiceye.service;

import org.springframework.stereotype.Service;

@Service
public class RiskService {

    public int calculateRisk(String type, int currentScore) {

        int addedRisk = 0;

        switch (type.toUpperCase()) {
            case "NO_HELMET":
                addedRisk = 15;
                break;
            case "OVERSPEED":
                addedRisk = 20;
                break;
            case "SIGNAL_JUMP":
                addedRisk = 25;
                break;
            default:
                addedRisk = 5;
        }

        return currentScore + addedRisk;
    }
}