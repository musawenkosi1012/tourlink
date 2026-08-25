# 10. Geospatial Architecture (PostGIS)

## 1. Spatial Queries & Standard Functions
- **Radius Search**: Uses `ST_DWithin(d.geom::geography, ST_SetSRID(ST_MakePoint(:lng, :lat), 4326)::geography, :radiusMeters)` for exact geodesic distance calculations on the earth ellipsoid.
- **Distance Calculation**: Uses `ST_Distance(a.geom::geography, b.geom::geography)` returning distance in meters.
- **Bounding Box Query**: Uses `ST_MakeEnvelope(:minLng, :minLat, :maxLng, :maxLat, 4326)` for viewport map searches.

## 2. Coordinate System
Standard Coordinate System: **WGS 84 (EPSG:4326)**.
All latitude/longitude values stored in decimal degrees.
