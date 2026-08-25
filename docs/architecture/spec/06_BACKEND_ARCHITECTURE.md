# 06. Backend Layered Architecture (Spring Boot)

Target Stack: **Java 17+ / Spring Boot 3.x (Modular Monolith)**.

---

## 4-Layer Architecture Hierarchy

```
[REST Controllers & OpenAPI Specs]   <-- Presentation Layer (DTOs, Input Validation)
               │
               ▼
[Application Services & Events]      <-- Application Layer (Use Cases, Transactions, Orchestration)
               │
               ▼
[Domain Entities & Aggregates]       <-- Domain Layer (Business Rules, Invariants, Values)
               │
               ▼
[JPA Repositories & Adapters]        <-- Infrastructure Layer (PostgreSQL/PostGIS, Redis, AI API Client)
```

---

## Technical Standards
- **Spring Data JPA & Hibernate**: Object-Relational Mapping for relational tables.
- **Spring Security**: Stateless Bearer JWT Filter chain with `@EnableMethodSecurity`.
- **HikariCP**: Connection pooling configured for maximum 20 concurrent connections.
- **Liquibase**: Database schema migration changelogs executed on application startup.
