# TOURLINK SYSTEM ARCHITECTURE SPECIFICATION
## Master Technical Architecture Blueprint — Version 1.0

```
============================================================
TOURLINK — SYSTEM ARCHITECTURE SPECIFICATION
VERSION 1.0 — PRODUCTION-GRADE ARCHITECTURE
============================================================
```

---

## 1. ARCHITECTURAL BASELINE & STYLE
- **Architecture Style**: MODULAR MONOLITH
- **Backend Stack**: Java 17+ / Spring Boot 3.x (Modular Package Structure)
- **Frontend Stack**: React 18+ / TypeScript / Vanilla CSS SPA
- **Database Engine**: PostgreSQL 15+ with PostGIS 3.x Spatial Extension
- **Caching Engine**: Redis Container (Port 6379)
- **Security Engine**: Spring Security + Stateless Bearer JWT + RBAC
- **AI Gateway**: Provider-Agnostic AI Gateway Abstraction Layer with RAG Grounding & Deterministic Tool Calling

---

## 2. SYSTEM ARCHITECTURE INVARIANT
```
                    TOURLINK PLATFORM
                           │
        ┌──────────────────┴──────────────────┐
        │                                     │
    REACT SPA                         SPRING BOOT MONOLITH
(Presentation / UI)                   (Business Authority)
                                              │
                         ┌────────────────────┼────────────────────┐
                         │                    │                    │
                     PostgreSQL             Redis             AI Gateway
                (Authoritative DB)     (Cache Layer)               │
                         │                                  External LLM API
               VERIFIED TOURISM DATA                         (Function Calling)
```

---

## 3. BOUNDED CONTEXTS & MODULE ISOLATION (8 Domains)
1. `com.tourlink.core`: Shared exceptions, security filters, base configurations.
2. `com.tourlink.auth`: Authentication, JWT issuance, RBAC token verification.
3. `com.tourlink.tenant`: Organization identity & tenant boundary isolation.
4. `com.tourlink.destination`: Spatial destinations, PostGIS radius queries.
5. `com.tourlink.listing`: Accommodation, Restaurant, Activity, Transport listings & prices.
6. `com.tourlink.ai`: AI Gateway, Function Calling tool execution, Grounding validator.
7. `com.tourlink.itinerary`: Itinerary generator, Deterministic cost optimizer, PDF exporter.
8. `com.tourlink.analytics`: Anonymized visitor flow analytics & authority reporting.

---

## 4. ARCHITECTURE DOCUMENTATION MAP
The complete production-grade technical architecture is detailed in 37 specialized specification documents in `/docs/architecture/spec/`:
- `01_SYSTEM_CONTEXT.md` (C4 Context)
- `02_C4_CONTAINER_ARCHITECTURE.md` (C4 Containers)
- `03_C4_COMPONENT_ARCHITECTURE.md` (C4 Components)
- `04_DOMAIN_ARCHITECTURE.md` (DDD Bounded Contexts)
- `05_MODULE_BOUNDARIES.md` (Package Isolation & ArchUnit)
- `06_BACKEND_ARCHITECTURE.md` (Spring Boot Layers)
- `07_FRONTEND_ARCHITECTURE.md` (React Architecture)
- `08_DATABASE_ARCHITECTURE.md` (PostgreSQL / PostGIS DDL)
- `09_SEARCH_ARCHITECTURE.md` (Full-Text Search Engine)
- `10_GEOSPATIAL_ARCHITECTURE.md` (PostGIS Spatial Queries)
- `11_AI_ARCHITECTURE.md` (AI Gateway & Tool Calling)
- `12_ITINERARY_ARCHITECTURE.md` (Itinerary Validation Pipeline)
- `13_TRIP_COST_ARCHITECTURE.md` (Deterministic Cost Calculations)
- `14_AUTHENTICATION_ARCHITECTURE.md` (JWT & Token Claims)
- `15_AUTHORIZATION_ARCHITECTURE.md` (RBAC & Tenant Boundaries)
- `16_SECURITY_ARCHITECTURE.md` (OWASP & Threat Modeling)
- `17_PRIVACY_ARCHITECTURE.md` (Data Classification & PII Protection)
- `18_API_ARCHITECTURE.md` (OpenAPI REST Specifications)
- `19_EVENT_ARCHITECTURE.md` (Spring In-Process Events)
- `20_CACHING_ARCHITECTURE.md` (Redis Cache Policies)
- `21_MEDIA_ARCHITECTURE.md` (Asset Uploads & Storage)
- `22_NOTIFICATION_ARCHITECTURE.md` (In-app, Email, SMS Dispatch)
- `23_ANALYTICS_ARCHITECTURE.md` (Authority Analytics)
- `24_AUDIT_ARCHITECTURE.md` (Tamper-Resistant Audit Trail)
- `25_OBSERVABILITY_ARCHITECTURE.md` (Logging, Metrics, Health Probes)
- `26_PERFORMANCE_ARCHITECTURE.md` (Sub-200ms Latency Budgets)
- `27_RELIABILITY_ARCHITECTURE.md` (Resilience4j Circuit Breakers)
- `28_TEST_ARCHITECTURE.md` (Testing Pyramid & Four-Truth Matrix)
- `29_DEPLOYMENT_ARCHITECTURE.md` (Docker Containerization)
- `30_SCALABILITY_ARCHITECTURE.md` (Scaling Strategy)
- `31_DATABASE_MIGRATION_STRATEGY.md` (Liquibase Changelogs)
- `32_AGENT_ARCHITECTURE_BOUNDARIES.md` (Worktree Path Locks)
- `33_ARCHITECTURE_TESTING.md` (Automated ArchUnit Checks)
- `34_ARCHITECTURE_DECISIONS.md` (ADR-001 through ADR-017)
- `35_ARCHITECTURE_RISKS.md` (Architecture Risk Matrix)
- `36_ARCHITECTURE_OPEN_ISSUES.md` (Open Architectural Issues)
- `37_ARCHITECTURE_TRACEABILITY.md` (Traceability Matrix)

---

## 5. FOUR-TRUTH VERIFICATION INTEGRATION
$$\text{CODE TRUTH} + \text{TEST TRUTH} + \text{RUNTIME TRUTH} + \text{SPECIFICATION TRUTH} = \text{VERIFIED FEATURE}$$
Architecture mandates independent agent verification; no implementation subagent can verify its own output.
