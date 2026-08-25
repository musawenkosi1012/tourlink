# 26. Performance Architecture & Latency Budgets

- **REST APIs**: Sub-200ms p95 targets achieved via Spring Data JPA indexed queries and Redis caching.
- **PostGIS Spatial**: Sub-100ms targets achieved via GIST spatial indexing.
- **AI Gateway**: Sub-3000ms targets achieved via optimized LLM function calling context buffers.
- **HikariCP**: Max 20 connections per Spring Boot instance; connection timeout 10000ms.
