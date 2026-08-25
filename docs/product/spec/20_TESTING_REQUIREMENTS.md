# 20. Testing & Verification Requirements

## 1. Testing Cascade & Four-Truth Verification Principle
Every TourLink feature must satisfy the **Four-Truth Verification Principle**:
$$\text{CODE TRUTH} + \text{TEST TRUTH} + \text{RUNTIME TRUTH} + \text{SPECIFICATION TRUTH} = \text{VERIFIED FEATURE}$$

## 2. Test Execution Layers
1. **Feature Unit & Slice Tests**: JUnit 5 + Mockito (Backend), Vitest + React Testing Library (Frontend).
2. **5-Tier Integration Testing**:
   - `INT-01`: API Integration (RestAssured)
   - `INT-02`: Database / PostGIS Integration
   - `INT-03`: AI Gateway Tool Calling Integration
   - `INT-04`: Security & Tenant Isolation Integration
   - `INT-05`: End-to-End Workflow Integration
3. **3-Tier Chrome QA Automation**:
   - `CHR-01`: Functional Browser QA
   - `CHR-02`: Visual & Responsive Layout QA
   - `CHR-03`: Specification Compliance QA
