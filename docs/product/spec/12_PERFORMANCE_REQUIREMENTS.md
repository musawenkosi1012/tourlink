# 12. Performance & Scalability Requirements

## 1. Latency Budgets (p95 Targets)
- **Standard REST APIs**: $< 200\text{ms}$ response time.
- **PostGIS Spatial Radius Queries**: $< 100\text{ms}$ execution time.
- **AI Gateway Intent Parsing + Grounded Tool Execution**: $< 3000\text{ms}$ end-to-end response time.
- **Frontend SPA Initial Load**: $< 1.5\text{s}$ First Contentful Paint (FCP) over 3G/4G network.

## 2. Database & Spatial Indexing
- PostGIS spatial GIST indices on `destinations.geom` and `businesses.geom` columns.
- Redis cache layer for high-read, low-change entities (Destinations, Categories, Taxonomy). Cache TTL: 24 hours.

## 3. Frontend Performance
- React bundle size limit: $< 350\text{KB}$ gzipped initial chunk.
- Code splitting via dynamic `import()` for lazy loading feature routes (Dashboard, Itinerary Builder, Business Portal).
