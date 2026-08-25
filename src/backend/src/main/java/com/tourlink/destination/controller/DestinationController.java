package com.tourlink.destination.controller;

import com.tourlink.destination.domain.Destination;
import com.tourlink.destination.repository.DestinationRepository;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/destinations")
public class DestinationController {

    private final DestinationRepository destinationRepository;

    public DestinationController(DestinationRepository destinationRepository) {
        this.destinationRepository = destinationRepository;
    }

    @GetMapping
    public ResponseEntity<List<Destination>> getAllDestinations() {
        return ResponseEntity.ok(destinationRepository.findAll());
    }

    @GetMapping("/{id}")
    public ResponseEntity<Destination> getDestinationById(@PathVariable UUID id) {
        Destination destination = destinationRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Destination not found."));
        return ResponseEntity.ok(destination);
    }

    @GetMapping("/nearby")
    public ResponseEntity<List<Destination>> getNearbyDestinations(
            @RequestParam double lat,
            @RequestParam double lng,
            @RequestParam(defaultValue = "50") double radiusKm) {
        List<Destination> nearby = destinationRepository.findNearbyDestinations(lat, lng, radiusKm);
        return ResponseEntity.ok(nearby);
    }
}
