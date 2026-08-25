# 22. Implementation Order & Topological Batches

Development proceeds strictly by topological execution batches.

- **Batch 1 (Core Base)**: `FEATURE-001` (Core Monolith Setup)
- **Batch 2 (Auth & Spatial Foundation)**: `FEATURE-002` (Auth/JWT), `FEATURE-006` (PostGIS Spatial Engine)
- **Batch 3 (Tenant & AI Intent Base)**: `FEATURE-003` (Roles & Tenants), `FEATURE-004` (Tourist Profile), `FEATURE-007` (Destination Discovery), `FEATURE-013` (AI Intent Gateway)
- **Batch 4 (Business Onboarding)**: `FEATURE-005` (Business Onboarding & Verification)
- **Batch 5 (Listings - Parallel Execution)**: `FEATURE-008` (Lodging), `FEATURE-009` (Restaurants), `FEATURE-010` (Activities), `FEATURE-011` (Transport)
- **Batch 6 (Aggregation & Tool Calling)**: `FEATURE-012` (Business Profile Views), `FEATURE-014` (AI Tool Calling & Grounding)
- **Batch 7 (Itinerary Generation)**: `FEATURE-015` (AI Automated Itinerary Generator)
- **Batch 8 (Optimization & Export)**: `FEATURE-016` (AI Budget Optimizer), `FEATURE-017` (Interactive Export & Inquiry)
