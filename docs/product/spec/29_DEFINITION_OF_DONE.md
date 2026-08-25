# 29. Definition of Done (DoD)

A feature is certified **DONE** and eligible for release promotion if and only if all 14 machine-enforced criteria pass with verifiable evidence:

- [ ] **1. Approved Specification Exists**: Specification committed in `/docs/product/spec/`.
- [ ] **2. OpenAPI Contract Enforced**: Explicit REST endpoints & payloads committed.
- [ ] **3. Upstream Dependencies Complete**: All parent dependency nodes report `COMPLETE`.
- [ ] **4. Backend Implementation Complete**: Spring Boot module implemented without domain leak.
- [ ] **5. Frontend Implementation Complete**: React + TS UI implemented with responsive design.
- [ ] **6. Backend Unit Tests Pass**: JUnit 5 suite reports 0 failures.
- [ ] **7. Frontend Component Tests Pass**: Vitest / RTL suite reports 0 failures.
- [ ] **8. Feature Acceptance Tests Pass**: Dedicated Feature Tester (`FT-xxx`) approves 100% of acceptance criteria.
- [ ] **9. 5-Tier Integration Tests Pass**: `INT-01` through `INT-05` report 100% pass rate.
- [ ] **10. Browser QA Passes**: `CHR-01` (Functional) & `CHR-02` (Visual) pass.
- [ ] **11. Security Verification Passes**: RBAC, JWT validation, and tenant isolation verified.
- [ ] **12. Specification Compliance Certified**: `CHR-03` audit confirms zero missing, partial, or unauthorized features.
- [ ] **13. Documentation Updated**: Docs sync complete.
- [ ] **14. Four-Truth Verification Certified**: `CODE TRUTH` + `TEST TRUTH` + `RUNTIME TRUTH` + `SPECIFICATION TRUTH` = `VERIFIED FEATURE`.
