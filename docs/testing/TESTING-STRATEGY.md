# TourLink Testing Strategy & Evidence Standards

This document establishes the mandatory testing policy and evidence verification pipeline for TourLink.

---

## 1. Testing Hierarchy

### Stage 1: Feature Testing (FT-xxx)
- **Scope**: Isolated feature acceptance criteria.
- **Tools**: 
  - Backend: JUnit 5 + Mockito + Spring Boot Test (`@WebMvcTest`, `@DataJpaTest`).
  - Frontend: Vitest / Jest + React Testing Library.
- **Requirement**: 100% passing rate on feature acceptance criteria.

### Stage 2: 5-Tier Integration Testing (INT-01..05)
- `INT-01` (API Integration): REST endpoint verification, HTTP status codes, OpenAPI schema compliance using RestAssured.
- `INT-02` (Database Integration): PostGIS spatial queries, Liquibase migrations, Redis cache invalidation tests.
- `INT-03` (AI Integration): Tool calling validation, zero hallucination verification against seeded database, structured JSON output matching.
- `INT-04` (Security Integration): Spring Security RBAC, JWT token expiration, unauthorized access prevention, multi-tenant data leak checks.
- `INT-05` (End-to-End Business Workflows): Tourist search -> itinerary creation -> trip optimization -> booking journey.

### Stage 3: 3-Tier Chrome QA (CHR-01..03)
- `CHR-01` (Functional QA): Automated headless Chrome browser flow execution (DOM clicks, form submissions, navigation).
- `CHR-02` (Visual & Responsive QA): Screen dimensions, CSS layout integrity, mobile/tablet/desktop breakpoint testing.
- `CHR-03` (Specification Compliance QA): Automated verification comparing `MASTER-SPECIFICATION.md` requirements against actual application capability.

---

## 2. Evidence Verification Pipeline
Every task completion submission must produce a structured **Evidence Package** verified by `evidence_collector.py`.

### Required Evidence Package Contents:
1. `files_changed`: Exact list of modified files (must stay strictly within `allowed_file_paths`).
2. `build_output`: Compilation log showing clean build without warnings/errors.
3. `test_results`: XML/JSON test execution summary showing total tests, passes, failures, and skipped.
4. `api_verification`: OpenAPI contract compliance diff.
5. `chrome_qa_artifacts`: Screen captures, DOM snapshots, or browser test execution logs (when applicable).
6. `known_limitations`: Explicit declaration of any temporary constraints.

---

## 3. Mandatory Rules
- **No Evidence, No Pass**: Claims of "implemented successfully" without evidence result in instant task `REJECTED`.
- **Zero Regression**: Integration tests run on every pull request to ensure no regression across existing features.
