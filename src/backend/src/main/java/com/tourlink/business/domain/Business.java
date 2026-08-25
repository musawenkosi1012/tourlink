package com.tourlink.business.domain;

import jakarta.persistence.*;
import java.util.UUID;

@Entity
@Table(name = "businesses")
public class Business {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @Column(name = "tenant_id", nullable = false)
    private UUID tenantId;

    @Column(nullable = false)
    private String name;

    @Column(nullable = false)
    private String category; // HOTEL, LODGE, RESTAURANT, TOUR_OPERATOR, GUIDE, TRANSPORT

    @Column(name = "is_verified", nullable = false)
    private Boolean isVerified = false;

    @Column(name = "contact_email")
    private String contactEmail;

    @Column(name = "contact_phone")
    private String contactPhone;

    public Business() {}

    public Business(UUID tenantId, String name, String category, Boolean isVerified, String contactEmail, String contactPhone) {
        this.tenantId = tenantId;
        this.name = name;
        this.category = category;
        this.isVerified = isVerified;
        this.contactEmail = contactEmail;
        this.contactPhone = contactPhone;
    }

    public UUID getId() { return id; }
    public UUID getTenantId() { return tenantId; }
    public String getName() { return name; }
    public String getCategory() { return category; }
    public Boolean getIsVerified() { return isVerified; }
    public String getContactEmail() { return contactEmail; }
    public String getContactPhone() { return contactPhone; }

    public void setIsVerified(Boolean verified) { isVerified = verified; }
}
