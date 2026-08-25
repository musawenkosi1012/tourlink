# TourLink Definition of Done (DoD)

A feature domain is certified **DONE** and eligible for release promotion if and only if all 14 criteria are satisfied with verifiable evidence.

---

## 14-Point Definition of Done Checklist

- [ ] **1. Approved Specification Exists**: Feature specification with user stories and machine-testable acceptance criteria committed in `/docs/features/contracts/`.
- [ ] **2. OpenAPI Contract Enforced**: Explicit REST endpoints, payload schemas, and HTTP status codes defined and validated.
- [ ] **3. Upstream Dependencies Complete**: All parent dependency nodes in `DEPENDENCY-GRAPH.md` report status `COMPLETE`.
- [ ] **4. Backend Implementation Complete**: Spring Boot domain implementation follows modular monolith guidelines without cross-domain leak.
- [ ] **5. Frontend Implementation Complete**: React + TypeScript component UI implemented with responsive design and modern styling.
- [ ] **6. Backend Unit & Slice Tests Pass**: JUnit 5 + Spring Boot Test suite passes with 0 failures.
- [ ] **7. Frontend Component Tests Pass**: Vitest / React Testing Library suite passes with 0 failures.
- [ ] **8. Feature Acceptance Tests Pass**: Dedicated Feature Test agent (`FT-xxx`) verifies 100% of acceptance criteria.
- [ ] **9. 5-Tier Integration Tests Pass**: `INT-01` (API), `INT-02` (DB/PostGIS), `INT-03` (AI Grounding), `INT-04` (Security/JWT), and `INT-05` (E2E Workflows) pass.
- [ ] **10. Chrome Browser QA Passes**: Functional (`CHR-01`) and Visual/Responsive (`CHR-02`) browser automation tests pass.
- [ ] **11. Security Verification Passes**: RBAC, JWT validation, SQL injection prevention, and tenant isolation verified.
- [ ] **12. Specification Compliance Certified**: `CHR-03` verification confirms zero missing, partial, incorrect, or unauthorized features.
- [ ] **13. Documentation Updated**: API docs, setup guides, and architectural decision records updated in `/docs/`.
- [ ] **14. Clean Evidence Package Verification**: `evidence_collector.py` validates the complete evidence bundle.
