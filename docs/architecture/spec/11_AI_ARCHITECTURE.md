# 11. TourLink AI Gateway & Tool Grounding Architecture

## 1. Provider-Agnostic AI Gateway Pattern

```
React SPA
   │
   ▼ (REST Prompt Request)
Spring Boot AI Controller
   │
   ▼
AIGatewayService Interface
   ├── GeminiProviderAdapter
   ├── OpenAIProviderAdapter
   └── AnthropicProviderAdapter
   │
   ▼ (HTTPS API Call)
External LLM Provider
```

---

## 2. RAG & Tool Calling Flow
1. User prompt *"Find me a 3-day wildlife trip from Bulawayo"* received by `AIGatewayService`.
2. AI Gateway executes intent extraction tool call.
3. System fetches verified database records from `destination`, `business`, and `listing` tables via Spring Boot Application Services.
4. Verified JSON records are injected into the LLM context.
5. LLM constructs day-by-day itinerary JSON referencing ONLY provided database IDs.
6. Schema Validator verifies output before returning to React SPA.
