# 29. Deployment Architecture (Docker & Containerization)

Container composition defined via Docker & docker-compose:
- Container 1: `tourlink-frontend` (Nginx + React SPA static files, Port 3000)
- Container 2: `tourlink-backend` (Spring Boot JAR JDK 17, Port 8080)
- Container 3: `tourlink-db` (PostgreSQL 15 + PostGIS 3.x, Port 5432)
- Container 4: `tourlink-redis` (Redis 7.x, Port 6379)
