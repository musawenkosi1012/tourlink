# 28. Test Architecture & Four-Truth Matrix

Testing Pyramid Architecture:
1. **Unit Tests**: JUnit 5 + Mockito (Backend), Vitest + RTL (Frontend).
2. **5-Tier Integration Tests**: `INT-01` (API), `INT-02` (DB/PostGIS), `INT-03` (AI), `INT-04` (Security), `INT-05` (E2E).
3. **3-Tier Chrome QA**: `CHR-01` (Functional), `CHR-02` (Visual), `CHR-03` (Spec Compliance).

Every feature requires Four-Truth Verification (`CODE` + `TEST` + `RUNTIME` + `SPEC`).
