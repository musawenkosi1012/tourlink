package com.tourlink.attractions.domain;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.util.UUID;

@Entity
@Table(name = "attractions")
public class Attraction {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @Column(name = "destination_id", nullable = false)
    private UUID destinationId;

    @Column(nullable = false)
    private String name;

    @Column(columnDefinition = "TEXT")
    private String description;

    @Column(nullable = false)
    private Double latitude;

    @Column(nullable = false)
    private Double longitude;

    @Column(name = "entry_fee_usd", nullable = false)
    private BigDecimal entryFeeUsd = BigDecimal.ZERO;

    public Attraction() {}

    public Attraction(UUID destinationId, String name, String description, Double latitude, Double longitude, BigDecimal entryFeeUsd) {
        this.destinationId = destinationId;
        this.name = name;
        this.description = description;
        this.latitude = latitude;
        this.longitude = longitude;
        this.entryFeeUsd = entryFeeUsd;
    }

    public UUID getId() { return id; }
    public UUID getDestinationId() { return destinationId; }
    public String getName() { return name; }
    public String getDescription() { return description; }
    public Double getLatitude() { return latitude; }
    public Double getLongitude() { return longitude; }
    public BigDecimal getEntryFeeUsd() { return entryFeeUsd; }
}
