# 20. Redis Caching Architecture

Target Engine: **Redis Container (Port 6379)** using Spring Cache & Lettuce driver.

---

## Cache Policy Table

| Cache Name | Key Strategy | TTL | Invalidation Trigger |
|---|---|---|---|
| `destinations_all` | `destinations::list` | 24 Hours | Admin Destination Update |
| `destination_detail` | `destination::{id}` | 24 Hours | Admin Destination Update |
| `business_public` | `business::{id}` | 6 Hours | Business Listing Update |
| `categories` | `categories::all` | 7 Days | System Config Update |
