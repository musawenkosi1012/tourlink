# 11. Security & Privacy Requirements

## 1. Authentication & JWT Architecture
- **Stateless JWT Authentication**: Spring Security handles authentication via signed JWTs (HMAC-SHA512 / RSA-256).
- **Token Claims**: Subject (User ID), Tenant ID, Roles (`ROLE_TOURIST`, `ROLE_BUSINESS_OWNER`, `ROLE_ADMIN`, etc.), Expiry (15 min access token, 7 day HTTP-only refresh cookie).

## 2. Authorization & Tenant Isolation
- **Role-Based Access Control (RBAC)**: Enforced via `@PreAuthorize("hasRole('ROLE_BUSINESS_OWNER')")` on Spring Boot controllers.
- **Tenant Isolation**: Database queries for organization resources MUST filter by `WHERE tenant_id = :current_tenant_id`.

## 3. Vulnerability Mitigation (OWASP Top 10)
- **SQL Injection**: Enforced via Spring Data JPA parameterized queries and Liquibase migrations.
- **Cross-Site Scripting (XSS)**: React auto-escaping, Content Security Policy (CSP) headers, and DOMPurify for rich content.
- **Rate Limiting**: Spring Boot Bucket4j rate limiting (100 req/min for standard APIs, 10 req/min for AI Gateway endpoints).

## 4. Data Classification
- **PUBLIC**: Destination names, verified business listings, prices, operating hours.
- **INTERNAL**: Platform analytics, system performance logs.
- **SENSITIVE**: User email, phone number, saved travel history.
- **HIGHLY_SENSITIVE**: Password hashes (BCrypt strength 12), JWT signing keys, payment tokens.
