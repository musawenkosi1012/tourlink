# 13. Data Requirements & Database Schema Design

Target Database: **PostgreSQL + PostGIS Extension**.

---

## Core Domain Entities & Relationships

```mermaid
erDiagram
    USERS ||--o{ REVIEWS : writes
    USERS ||--o{ ITINERARIES : owns
    TENANTS ||--o{ USERS : employs
    TENANTS ||--o{ BUSINESSES : owns
    BUSINESSES ||--o{ LISTINGS : offers
    DESTINATIONS ||--o{ LISTINGS : locates
    ITINERARIES ||--o{ ITINERARY_ITEMS : contains
    LISTINGS ||--o{ ITINERARY_ITEMS : references
```

---

## Key Schema Tables

### 1. `users` Table
- `id` (UUID, PK)
- `email` (VARCHAR(255), UNIQUE, NOT NULL)
- `password_hash` (VARCHAR(255), NOT NULL)
- `full_name` (VARCHAR(150))
- `role` (VARCHAR(50), NOT NULL) -- TOURIST, BUSINESS_OWNER, ADMIN, etc.
- `tenant_id` (UUID, FK -> tenants.id, NULLABLE)
- `created_at` (TIMESTAMPTZ, DEFAULT NOW())

### 2. `destinations` Table
- `id` (UUID, PK)
- `name` (VARCHAR(200), NOT NULL)
- `region` (VARCHAR(100), NOT NULL) -- Matabeleland North, Manicaland, etc.
- `description` (TEXT)
- `geom` (GEOMETRY(Point, 4326), NOT NULL) -- PostGIS Spatial Coordinate
- `category` (VARCHAR(50)) -- NATIONAL_PARK, HERITAGE_SITE, WATERFALL, LAKE

### 3. `businesses` Table
- `id` (UUID, PK)
- `tenant_id` (UUID, FK -> tenants.id, NOT NULL)
- `name` (VARCHAR(200), NOT NULL)
- `category` (VARCHAR(50), NOT NULL) -- HOTEL, LODGE, RESTAURANT, TOUR_OPERATOR, GUIDE, TRANSPORT
- `is_verified` (BOOLEAN, DEFAULT FALSE)
- `contact_email` (VARCHAR(200))
- `contact_phone` (VARCHAR(50))
- `geom` (GEOMETRY(Point, 4326))

### 4. `listings` Table
- `id` (UUID, PK)
- `business_id` (UUID, FK -> businesses.id, NOT NULL)
- `destination_id` (UUID, FK -> destinations.id, NOT NULL)
- `title` (VARCHAR(200), NOT NULL)
- `listing_type` (VARCHAR(50)) -- ROOM_TIER, TOUR_ACTIVITY, MENU_ITEM, TRANSPORT_TRANSFER
- `price_usd` (NUMERIC(10,2), NOT NULL)
- `amenities` (JSONB)
- `price_last_updated_at` (TIMESTAMPTZ, DEFAULT NOW())

### 5. `itineraries` Table
- `id` (UUID, PK)
- `user_id` (UUID, FK -> users.id, NOT NULL)
- `title` (VARCHAR(200), NOT NULL)
- `origin` (VARCHAR(100))
- `duration_days` (INT, NOT NULL)
- `total_estimated_cost_usd` (NUMERIC(10,2), NOT NULL)
- `created_at` (TIMESTAMPTZ, DEFAULT NOW())

### 6. `itinerary_items` Table
- `id` (UUID, PK)
- `itinerary_id` (UUID, FK -> itineraries.id, NOT NULL)
- `day_number` (INT, NOT NULL)
- `listing_id` (UUID, FK -> listings.id, NOT NULL)
- `custom_notes` (TEXT)
- `item_cost_usd` (NUMERIC(10,2), NOT NULL)
