# 12. Itinerary Architecture & Validation Pipeline

Separates AI proposal generation from application validation and database persistence.

```
AI Proposal Generation
   │
   ▼
[1. Foreign Key Verification] ──► Checks destinationId & listingId exist in PostgreSQL.
   │
   ▼
[2. Availability & Policy Check] ──► Confirms listing active status.
   │
   ▼
[3. Deterministic Cost Calculation] ──► Sums exact item rates.
   │
   ▼
[4. User Interactive Confirmation] ──► Tourist modifies or confirms.
   │
   ▼
[5. Itinerary Persistence] ──► Saves to `itineraries` and `itinerary_items` tables.
```
