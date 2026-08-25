# 25. Observability & Telemetry Architecture

- **Structured Logging**: Logback JSON formatted logs containing `timestamp`, `level`, `correlation_id`, `class`, `message`.
- **Metrics**: Spring Boot Actuator + Micrometer exposing JVM memory, HikariCP pool usage, REST latency histograms.
- **Probes**: `/actuator/health/liveness` and `/actuator/health/readiness` endpoints.
