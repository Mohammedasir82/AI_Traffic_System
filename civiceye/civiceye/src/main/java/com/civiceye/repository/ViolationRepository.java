package com.civiceye.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import com.civiceye.model.Violation;

public interface ViolationRepository extends JpaRepository<Violation, Long> {
}