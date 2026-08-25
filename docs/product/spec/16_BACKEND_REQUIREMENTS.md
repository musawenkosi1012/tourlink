# 16. Backend Architecture & Spring Boot Boundaries

Target Technology: **Java 17+ / Spring Boot (Modular Monolith)**.

---

## Package Boundary Architecture

```
src/backend/src/main/java/com/tourlink/
├── core/             # Base configurations, exceptions, security filters
├── auth/             # User, Tenant, JWT, Spring Security RBAC
├── destination/      # Destination entities, PostGIS spatial queries
├── business/         # Business profiles, Verification badge workflow
├── listing/          # Accommodation, Restaurant, Activity, Transport listings
├── ai/               # AI Gateway, Tool Calling execution, Grounding service
├── itinerary/        # Itinerary generator, Budget optimizer, PDF export
└── admin/            # Verification audit, platform telemetry
```

---

## Architectural Rules
1. **No Business Logic in Controllers**: Controllers handle HTTP validation and delegate immediately to Application Services.
2. **No UI Logic in Repositories**: Spring Data JPA repositories execute query methods and PostGIS spatial queries cleanly.
3. **Domain Event Decoupling**: Modifications trigger Spring `@EventListener` events for notifications and audit logging.
