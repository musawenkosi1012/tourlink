# 08. Database Architecture & ER Design

Target Engine: **PostgreSQL 15+ with PostGIS 3.x Spatial Extension**.

---

## Spatial & Indexing Architecture
- Geometry Column Type: `GEOMETRY(Point, 4326)` for WGS84 latitude/longitude spatial coordinates.
- Spatial Index: `CREATE INDEX idx_destinations_geom ON destinations USING GIST(geom);`
- B-Tree Indices: Created on foreign keys (`business_id`, `destination_id`, `tenant_id`, `user_id`) and status fields (`is_verified`).

---

## Schema DDL Definition Summary

```sql
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE tenants (
    id UUID PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE users (
    id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(id),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(150),
    role VARCHAR(50) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE destinations (
    id UUID PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    region VARCHAR(100) NOT NULL,
    description TEXT,
    geom GEOMETRY(Point, 4326) NOT NULL,
    category VARCHAR(50) NOT NULL
);
CREATE INDEX idx_destinations_geom ON destinations USING GIST(geom);

CREATE TABLE businesses (
    id UUID PRIMARY KEY,
    tenant_id UUID REFERENCES tenants(id) NOT NULL,
    name VARCHAR(200) NOT NULL,
    category VARCHAR(50) NOT NULL,
    is_verified BOOLEAN DEFAULT FALSE,
    geom GEOMETRY(Point, 4326)
);

CREATE TABLE listings (
    id UUID PRIMARY KEY,
    business_id UUID REFERENCES businesses(id) NOT NULL,
    destination_id UUID REFERENCES destinations(id) NOT NULL,
    title VARCHAR(200) NOT NULL,
    listing_type VARCHAR(50) NOT NULL,
    price_usd NUMERIC(10,2) NOT NULL,
    price_last_updated_at TIMESTAMPTZ DEFAULT NOW()
);
```
