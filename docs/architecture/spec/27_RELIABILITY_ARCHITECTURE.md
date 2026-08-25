# 27. Reliability & Resilience Architecture (Resilience4j)

- **Circuit Breaker**: Resilience4j circuit breaker on external AI provider calls (50% failure rate threshold over 10 calls triggers OPEN state for 30s).
- **Retry & Backoff**: Maximum 3 retries with exponential backoff ($200\text{ms} \rightarrow 400\text{ms} \rightarrow 800\text{ms}$).
- **Graceful Fallback**: External AI outage falls back to deterministic SQL recommendation engine.
