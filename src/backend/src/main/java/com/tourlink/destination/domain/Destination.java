package com.tourlink.destination.domain;

import jakarta.persistence.*;
import java.util.UUID;

@Entity
@Table(name = "destinations")
public class Destination {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @Column(nullable = false)
    private String name;

    @Column(nullable = false)
    private String region; // Matabeleland North, Manicaland, Masvingo, etc.

    @Column(columnDefinition = "TEXT")
    private String description;

    @Column(nullable = false)
    private Double latitude;

    @Column(nullable = false)
    private Double longitude;

    @Column(nullable = false)
    private String category; // NATIONAL_PARK, HERITAGE_SITE, WATERFALL, LAKE

    public Destination() {}

    public Destination(String name, String region, String description, Double latitude, Double longitude, String category) {
        this.name = name;
        this.region = region;
        this.description = description;
        this.latitude = latitude;
        this.longitude = longitude;
        this.category = category;
    }

    public UUID getId() { return id; }
    public String getName() { return name; }
    public String getRegion() { return region; }
    public String getDescription() { return description; }
    public Double getLatitude() { return latitude; }
    public Double getLongitude() { return longitude; }
    public String getCategory() { return category; }
}
