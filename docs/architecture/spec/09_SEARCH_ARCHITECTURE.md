# 09. Deterministic Search Architecture

Designed independently from AI. Uses PostgreSQL Full-Text Search and PostGIS spatial queries.

---

## 1. Search Query Pipeline

```
Search Input (Keyword / Filters / Lat-Lng)
   │
   ▼
PostgreSQL Query Builder
   ├── Full-Text Search Filter (to_tsquery('english', :keywords))
   ├── Category & Price Range Filter (listing_type, price_usd <= :maxPrice)
   └── Spatial Distance Filter (ST_DWithin(geom, ST_MakePoint(:lng, :lat), :radiusMeters))
   │
   ▼
PostgreSQL Execution (GIST + B-Tree Indices)
   │
   ▼
Ranked Result Set (Sub-100ms Latency)
```

---

## 2. Decision Rationale
PostgreSQL Full-Text Search + PostGIS spatial indexing eliminates the operational complexity, memory overhead, and licensing costs of external search clusters (Elasticsearch/OpenSearch) during the MVP phase.
