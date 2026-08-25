# TourLink Release Gates

No release candidate or build deployment may proceed unless all 8 Release Gates pass validation via `release_gate_keeper.py`.

---

## The 8 Release Gates

### GATE-01: Architecture Validated
- Modular monolith boundaries intact.
- Zero unauthorized microservices introduced.
- PostGIS, Redis, Spring Boot, React stack compliance verified.

### GATE-02: Feature Implementation Validated
- All targeted features for the release tier (MVP / V1 / V2) are fully implemented.
- Zero mock or placeholder endpoints in production build.

### GATE-03: Feature Tests Pass
- 100% of feature-level unit and slice tests pass across backend and frontend.

### GATE-04: Integration Tests Pass
- `INT-01` (API Contracts), `INT-02` (Database/PostGIS), `INT-03` (AI Grounding), `INT-04` (Security/JWT), and `INT-05` (End-to-End Workflows) report 100% pass rate.

### GATE-05: Browser Tests Pass
- `CHR-01` (Functional UI) and `CHR-02` (Visual/Responsive) pass clean execution without console errors or layout breakage.

### GATE-06: Security Verification Passes
- OWASP audit clean.
- Spring Security RBAC and tenant isolation verified.
- No exposed credentials or unencrypted tokens.

### GATE-07: Specification Compliance Passes
- `CHR-03` audit confirms exact match between `MASTER-SPECIFICATION.md` requirements and application capability. Zero unauthorized scope additions.

### GATE-08: MVP Demonstration Workflow Passes
- Successful execution of the end-to-end tourist travel request workflow:
  1. Natural language request ("Find me a cheap 3-day wildlife trip from Bulawayo").
  2. Intent detection & tool calling against verified TourLink data.
  3. Destination, accommodation, activity, and transport discovery.
  4. Real price retrieval & trip cost calculation.
  5. Optimized itinerary generation & rendering.
