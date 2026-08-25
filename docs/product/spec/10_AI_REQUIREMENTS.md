# 10. AI Gateway Architecture & Requirements

## 1. AI Gateway Architecture
The TourLink AI System uses a provider-agnostic AI Gateway abstraction layer.

```
React SPA
   │
   ▼ (REST Request)
Spring Boot Backend Controller
   │
   ▼
TourLink AI Gateway Service
   ├── Intent Extractor
   ├── Function Calling / Tool Calling Manager
   └── RAG Grounding Engine (PostgreSQL / PostGIS Querying)
   │
   ▼ (HTTP API Call with Provider API Key)
External AI Provider API (Gemini / OpenAI / Anthropic)
   │
   ▼ (Structured Function Call Response)
AI Gateway Response Validator (Zero Hallucination Filter)
   │
   ▼
Frontend Rendering (Structured Itinerary JSON)
```

---

## 2. Approved AI Tool Calling Schemas
The AI provider accesses TourLink verified database records ONLY through explicit backend tool interfaces:

1. `searchDestinations(origin, category, radiusKm)`
2. `searchAccommodation(destinationId, maxPricePerNight, amenities)`
3. `searchActivities(destinationId, category, maxEntryFee)`
4. `searchTransport(origin, destination, maxPrice)`
5. `getPrices(listingIds[])`
6. `calculateTripCost(lodgingIds[], activityIds[], transportIds[])`

---

## 3. Anti-Hallucination & Security Guardrails
- **Prompt Injection Defense**: User queries are sanitized before template injection. System instructions enforce JSON output schemas exclusively.
- **Provider Secrets Safety**: AI provider API keys are stored securely in backend secrets (`application.yml` / env vars). Never exposed to React client.
- **Circuit Breaker & Fallback**: If external AI API times out (> 5000ms) or returns invalid JSON, the system falls back gracefully to a deterministic SQL-based recommendation engine.
