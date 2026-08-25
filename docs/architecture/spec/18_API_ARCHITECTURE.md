# 18. API Architecture & REST Specifications

OpenAPI 3.0 standard. All endpoints prefixed with `/api/v1`.

---

## Error Response Format
```json
{
  "timestamp": "2026-08-25T21:45:00Z",
  "status": 400,
  "error": "Bad Request",
  "message": "Invalid date range for itinerary request.",
  "path": "/api/v1/ai/generate-itinerary",
  "correlation_id": "corr-8841-uuid"
}
```
