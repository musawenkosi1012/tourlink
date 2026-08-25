# TourLink Feature Registry

The Feature Registry catalogues all platform features and categorizes them across development tiers: **MVP**, **V1**, **V2**, and **Future/National Scale**.

---

## 1. Feature Lifecycle & State Machine
Every feature must follow this strict progression:
`PLANNED` → `SPECIFIED` → `DEPENDENCIES VERIFIED` → `BACKEND ASSIGNED` → `FRONTEND ASSIGNED` → `IMPLEMENTATION` → `FEATURE TESTING` → `FEATURE PASSED` → `INTEGRATION TESTING` → `CHROME QA` → `SPECIFICATION VERIFICATION` → `COMPLETE`.

---

## 2. MVP Tier Features (Phase 2 Target Scope)

| Feature ID | Feature Name | Domain / Pillar | Status | Dependencies |
|---|---|---|---|---|
| `FEATURE-001` | Platform Core & Database Setup | Platform Foundation | `PLANNED` | None |
| `FEATURE-002` | User Auth & JWT Security | Auth & Identity | `PLANNED` | `FEATURE-001` |
| `FEATURE-003` | User Roles & Tenant Isolation | Auth & Identity | `PLANNED` | `FEATURE-002` |
| `FEATURE-004` | Tourist Profile Management | Tourist Experience | `PLANNED` | `FEATURE-002` |
| `FEATURE-005` | Business Onboarding & Verification | Business Ecosystem | `PLANNED` | `FEATURE-003` |
| `FEATURE-006` | PostGIS Spatial Location Engine | Platform Foundation | `PLANNED` | `FEATURE-001` |
| `FEATURE-007` | Destination Discovery & Search | Destination Portal | `PLANNED` | `FEATURE-006` |
| `FEATURE-008` | Accommodation Listing Engine | Listings Management | `PLANNED` | `FEATURE-005`, `FEATURE-006` |
| `FEATURE-009` | Restaurant & Culinary Listings | Listings Management | `PLANNED` | `FEATURE-005`, `FEATURE-006` |
| `FEATURE-010` | Activity & Tour Listings | Listings Management | `PLANNED` | `FEATURE-005`, `FEATURE-006` |
| `FEATURE-011` | Transport Service Listings | Listings Management | `PLANNED` | `FEATURE-005`, `FEATURE-006` |
| `FEATURE-012` | Tourism Business Profile Views | Listings Management | `PLANNED` | `FEATURE-008`..`011` |
| `FEATURE-013` | AI Intent Parsing Gateway | AI Intelligence | `PLANNED` | `FEATURE-002` |
| `FEATURE-014` | AI Data Grounding & Tool Calling | AI Intelligence | `PLANNED` | `FEATURE-007`..`011`, `FEATURE-013` |
| `FEATURE-015` | AI Automated Itinerary Generator | AI Intelligence | `PLANNED` | `FEATURE-014` |
| `FEATURE-016` | AI Budget & Cost Optimizer | AI Intelligence | `PLANNED` | `FEATURE-015` |
| `FEATURE-017` | Interactive Itinerary View & Export | Trip Management | `PLANNED` | `FEATURE-015` |

---

## 3. V1 Tier Features (Post-MVP Commercial Launch)

| Feature ID | Feature Name | Domain / Pillar | Status | Dependencies |
|---|---|---|---|---|
| `FEATURE-018` | Unified Multi-item Shopping Cart | Marketplace | `PLANNED` | `FEATURE-017` |
| `FEATURE-019` | EcoCash & Local Mobile Payment | Payments | `PLANNED` | `FEATURE-018` |
| `FEATURE-020` | International Card Payment Gateway | Payments | `PLANNED` | `FEATURE-018` |
| `FEATURE-021` | Booking Confirmation & PDF Invoice | Marketplace | `PLANNED` | `FEATURE-019`, `FEATURE-020` |
| `FEATURE-022` | Tourist-to-Business In-App Chat | Communication | `PLANNED` | `FEATURE-004`, `FEATURE-005` |
| `FEATURE-023` | Verified Reviews & Rating System | Trust & Moderation | `PLANNED` | `FEATURE-021` |

---

## 4. V2 Tier Features (Expansion & Advanced Analytics)

| Feature ID | Feature Name | Domain / Pillar | Status | Dependencies |
|---|---|---|---|---|
| `FEATURE-024` | Multi-Tourist Collaborative Planning | Trip Management | `PLANNED` | `FEATURE-017` |
| `FEATURE-025` | Tourism Authority Visitor Analytics | Authority Dashboard | `PLANNED` | `FEATURE-021` |
| `FEATURE-026` | Regional Economic Impact Tracker | Authority Dashboard | `PLANNED` | `FEATURE-025` |
| `FEATURE-027` | Real-time Emergency Safety Alerts | Communication | `PLANNED` | `FEATURE-006` |

---

## 5. Feature Contract Specification Template
Before implementation of any feature begins, a formal feature specification file must be placed in `/docs/features/contracts/FEATURE-XXX.md` containing:
- **Feature ID & Name**
- **Business Objective**
- **Actors & Permissions**
- **User Stories**
- **Machine-Testable Acceptance Criteria**
- **Backend & Database Requirements**
- **Frontend & UX Requirements**
- **OpenAPI Specification Endpoint Schema**
- **Dependencies & Blockers**
- **Out of Scope Boundary**
