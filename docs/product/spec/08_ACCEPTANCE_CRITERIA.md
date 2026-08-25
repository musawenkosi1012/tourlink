# 08. Machine-Testable Acceptance Criteria

Observable, testable acceptance criteria for MVP core features.

### AC-002: User Auth & Security
- `POST /api/v1/auth/register` with valid payload returns HTTP 201 Created and user record.
- `POST /api/v1/auth/login` returns HTTP 200 OK with valid JWT access token containing subject, roles, and expiration timestamp.
- Requests to protected endpoints without `Authorization: Bearer <token>` header return HTTP 401 Unauthorized.

### AC-006: PostGIS Spatial Radius Search
- `GET /api/v1/destinations/nearby?lat=-20.15&lng=28.58&radiusKm=50` returns JSON array of destinations within 50km of coordinates.
- Spatial query executes with sub-100ms database response time.

### AC-013: AI Intent Parsing Gateway
- `POST /api/v1/ai/parse-intent` with payload `{"query": "Find me a cheap 3-day wildlife trip from Bulawayo"}` returns structured JSON:
  ```json
  {
    "origin": "Bulawayo",
    "duration_days": 3,
    "category": "WILDLIFE",
    "budget_tier": "CHEAP"
  }
  ```

### AC-016: AI Budget & Cost Optimizer
- Total estimated trip cost is calculated deterministically as:
  $$\text{Total Cost} = \sum \text{Lodging Nightly Rates} + \sum \text{Activity Entry Fees} + \sum \text{Transport Transfer Rates}$$
- If transport is selected, transport cost MUST be non-zero and included in the total.
- AI must NOT return price values that deviate from verified database records.
