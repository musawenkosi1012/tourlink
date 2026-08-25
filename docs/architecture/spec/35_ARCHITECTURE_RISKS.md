# 35. Architecture Risk Matrix

- **RISK-ARCH-001 (AI Provider Outage)**: External AI API unavailable. *Mitigation*: Fallback to SQL recommendation engine.
- **RISK-ARCH-002 (Spatial Query Bottleneck)**: Heavy geospatial queries slowing down search. *Mitigation*: PostGIS GIST spatial indexing + Redis cache.
- **RISK-ARCH-003 (Cross-Tenant Data Leak)**: Unauthorized access across business accounts. *Mitigation*: Server-side `@PreAuthorize` + `tenant_id` DB filtering.
