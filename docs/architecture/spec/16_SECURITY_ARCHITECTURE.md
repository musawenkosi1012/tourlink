# 16. Security Threat Modeling & Defenses

## 1. Threat Mitigation Matrix

| Threat Category | Attack Surface | Architecture Mitigation |
|---|---|---|
| **SQL Injection** | REST Search Queries | Spring Data JPA parameterized queries + Liquibase migrations |
| **XSS** | User Reviews & Profiles | React auto-escaping + CSP headers + DOMPurify |
| **CSRF** | State-changing APIs | Stateless JWT auth + `SameSite=Strict` refresh cookies |
| **Brute-Force & Denial of Service** | Login / AI Endpoints | Bucket4j Rate Limiting (100 req/min standard, 10 req/min AI) |
| **Prompt Injection** | AI Prompt Box | Input sanitization, fixed system prompt, strict JSON schema output |
| **IDOR / Privilege Escalation** | Business Dashboards | Server-side `@PreAuthorize` + `tenant_id` DB boundary checks |
