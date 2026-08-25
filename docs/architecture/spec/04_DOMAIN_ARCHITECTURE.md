# 04. Domain Architecture & DDD Bounded Contexts

TourLink is partitioned into 8 cohesive Bounded Contexts.

---

## 1. Bounded Context Map

```mermaid
graph TD
    AuthContext["Auth & Identity Bounded Context"]
    TenantContext["Organization & Tenant Context"]
    DestinationContext["Destination & Spatial Context"]
    ListingContext["Business Listings & Catalog Context"]
    AIContext["AI Gateway & Intelligence Context"]
    ItineraryContext["Itinerary & Cost Optimization Context"]
    ReviewContext["Reviews & Moderation Context"]
    AnalyticsContext["Authority & Analytics Context"]

    AuthContext ──►|Provides User Roles & Tokens| TenantContext
    TenantContext ──►|Owns Organization Identity| ListingContext
    DestinationContext ──►|Provides Spatial Geometry| ListingContext
    ListingContext ──►|Provides Verified Listings & Prices| AIContext
    DestinationContext ──►|Provides Verified Destinations| AIContext
    AIContext ──►|Proposes Candidate Itineraries| ItineraryContext
    ListingContext ──►|Provides Deterministic Prices| ItineraryContext
    ItineraryContext ──►|Provides Trip Data| AnalyticsContext
```

---

## 2. Aggregate Roots & Invariants
- **Auth Aggregate Root**: `User` entity. Invariant: Unique email address across platform.
- **Tenant Aggregate Root**: `Tenant` entity. Invariant: Organizes business entities; enforces data isolation.
- **Destination Aggregate Root**: `Destination` entity. Invariant: Geometry coordinate must be valid PostGIS Spatial Point (SRID 4326).
- **Listing Aggregate Root**: `Listing` entity. Invariant: Price stored in USD $> 0$; linked to valid `Business` and `Destination`.
- **Itinerary Aggregate Root**: `Itinerary` entity. Invariant: Contains ordered `ItineraryItems`; total cost calculated deterministically from referenced listings.
