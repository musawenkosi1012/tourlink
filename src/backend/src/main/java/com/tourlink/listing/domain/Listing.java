package com.tourlink.listing.domain;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;

@Entity
@Table(name = "listings")
public class Listing {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @Column(name = "business_id", nullable = false)
    private UUID businessId;

    @Column(name = "destination_id", nullable = false)
    private UUID destinationId;

    @Column(nullable = false)
    private String title;

    @Column(name = "listing_type", nullable = false)
    private String listingType; // ACCOMMODATION, RESTAURANT, ACTIVITY, TRANSPORT

    @Column(name = "price_usd", nullable = false)
    private BigDecimal priceUsd;

    @Column(name = "price_last_updated_at", nullable = false)
    private Instant priceLastUpdatedAt = Instant.now();

    public Listing() {}

    public Listing(UUID businessId, UUID destinationId, String title, String listingType, BigDecimal priceUsd) {
        this.businessId = businessId;
        this.destinationId = destinationId;
        this.title = title;
        this.listingType = listingType;
        this.priceUsd = priceUsd;
    }

    public UUID getId() { return id; }
    public UUID getBusinessId() { return businessId; }
    public UUID getDestinationId() { return destinationId; }
    public String getTitle() { return title; }
    public String getListingType() { return listingType; }
    public BigDecimal getPriceUsd() { return priceUsd; }
    public Instant getPriceLastUpdatedAt() { return priceLastUpdatedAt; }
}
