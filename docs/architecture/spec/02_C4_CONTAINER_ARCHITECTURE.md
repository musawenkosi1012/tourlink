# 02. C4 Level 2: Container Architecture

## 1. Container Diagram
Defines high-level deployable technical containers forming the TourLink application ecosystem.

```mermaid
graph TD
    Browser["User Web Browser (Desktop / Mobile)"]

    subgraph TourLink Host Environment ["TourLink Container Environment"]
        ReactApp["React TypeScript SPA Container (Port 3000 / Nginx)"]
        SpringBootApp["Spring Boot Monolith Container (Port 8080 / JDK 17)"]
        PostgresDB[("PostgreSQL + PostGIS DB Container (Port 5432)")]
        RedisCache[("Redis Cache Container (Port 6379)")]
    end

    AIProvider["External AI Provider API"]
    MapsAPI["External Maps Provider API"]

    Browser ──►|HTTP / Static Assets| ReactApp
    Browser ──►|HTTPS / REST JSON + JWT| SpringBootApp
    ReactApp ──►|Client-side Map Tiles| MapsAPI

    SpringBootApp ──►|JDBC / Spatial Queries| PostgresDB
    SpringBootApp ──►|Lettuce Redis Connection| RedisCache
    SpringBootApp ──►|HTTPS / REST Tool Calls| AIProvider
```

---

## 2. Container Specifications
- **React SPA**: Static asset container served via Nginx. Handles client-side routing, state management, and user interaction.
- **Spring Boot Monolith**: Java 17 execution container running Spring Boot 3.x. Contains all business domain logic, Spring Security JWT filter, and AI Gateway.
- **PostgreSQL + PostGIS**: Relational spatial database container storing persistent structured data, PostGIS geometry points, and GIST indices.
- **Redis Cache**: In-memory caching container storing fast-read reference data (destinations, categories) and rate-limiting bucket counters.
