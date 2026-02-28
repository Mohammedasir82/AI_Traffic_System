package com.civiceye.controller;

import org.springframework.web.bind.annotation.*;
import com.civiceye.model.Driver;
import com.civiceye.model.Violation;
import com.civiceye.repository.DriverRepository;
import com.civiceye.repository.ViolationRepository;
import com.civiceye.service.RiskService;
import java.util.List;

import java.util.Map;




@RestController
@RequestMapping("/violations")
@CrossOrigin
public class ViolationController {

    private final ViolationRepository violationRepository;
    private final DriverRepository driverRepository;
    private final RiskService riskService;

    public ViolationController(ViolationRepository violationRepository,
                               DriverRepository driverRepository,
                               RiskService riskService) {
        this.violationRepository = violationRepository;
        this.driverRepository = driverRepository;
        this.riskService = riskService;
    }

    @GetMapping
    public List<Violation> getAllViolations() {
        return violationRepository.findAll();
    }

    @PostMapping
    public Violation addViolation(@RequestBody Map<String, String> request) {

        String licenseNumber = request.get("licenseNumber");
        String type = request.get("type");
        String imagePath = request.get("imagePath");  // 🔥 NEW

        Driver driver = driverRepository.findByLicenseNumber(licenseNumber)
                .orElseGet(() -> {
                    Driver newDriver = new Driver();
                    newDriver.setName("Auto Detected");
                    newDriver.setLicenseNumber(licenseNumber);
                    newDriver.setRiskScore(0);
                    return driverRepository.save(newDriver);
                });

        int newScore = riskService.calculateRisk(type, driver.getRiskScore());
        driver.setRiskScore(newScore);
        driverRepository.save(driver);

        Violation violation = new Violation();
        violation.setType(type);
        violation.setImagePath(imagePath);  // 🔥 VERY IMPORTANT
        violation.setDriver(driver);

        return violationRepository.save(violation);


    }
}