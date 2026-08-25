package com.tourlink.bookings.domain;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.Instant;
import java.util.UUID;

@Entity
@Table(name = "bookings")
public class Booking {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @Column(name = "booking_reference", nullable = false, unique = true)
    private String bookingReference;

    @Column(name = "user_id", nullable = false)
    private UUID userId;

    @Column(name = "business_id", nullable = false)
    private UUID businessId;

    @Column(name = "booking_date", nullable = false)
    private LocalDate bookingDate;

    @Column(name = "guests_count", nullable = false)
    private Integer guestsCount = 1;

    @Column(name = "total_price_usd", nullable = false)
    private BigDecimal totalPriceUsd;

    @Column(nullable = false)
    private String status = "PENDING"; // PENDING, CONFIRMED, REJECTED, CANCELLED

    @Column(name = "created_at", nullable = false, updatable = false)
    private Instant createdAt = Instant.now();

    public Booking() {}

    public Booking(String bookingReference, UUID userId, UUID businessId, LocalDate bookingDate, Integer guestsCount, BigDecimal totalPriceUsd) {
        this.bookingReference = bookingReference;
        this.userId = userId;
        this.businessId = businessId;
        this.bookingDate = bookingDate;
        this.guestsCount = guestsCount;
        this.totalPriceUsd = totalPriceUsd;
    }

    public UUID getId() { return id; }
    public String getBookingReference() { return bookingReference; }
    public UUID getUserId() { return userId; }
    public UUID getBusinessId() { return businessId; }
    public LocalDate getBookingDate() { return bookingDate; }
    public Integer getGuestsCount() { return guestsCount; }
    public BigDecimal getTotalPriceUsd() { return totalPriceUsd; }
    public String getStatus() { return status; }
    public Instant getCreatedAt() { return createdAt; }

    public void setStatus(String status) { this.status = status; }
}
