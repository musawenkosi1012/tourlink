# 15. Authorization & Multi-Tenant Isolation Architecture

## 1. Role-Based Access Control (RBAC)
Enforced at Spring Boot controller & service levels via `@PreAuthorize("hasRole('ROLE_BUSINESS_OWNER')")`.

## 2. Multi-Tenant Boundary Enforcement
Preventing horizontal privilege escalation across business accounts:
- Database queries for tenant resources filter strictly by `tenant_id`.
- Application Service checks:
  ```java
  if (!business.getTenantId().equals(currentUser.getTenantId())) {
      throw new AccessDeniedException("Unauthorized cross-tenant resource access.");
  }
  ```
