# 23. Analytics & Tourism Authority Architecture

- **Separation of Concerns**: Operational search logs are written asynchronously to an `analytics_search_events` table via Spring Event Listeners.
- **Aggregation**: Pre-aggregated regional search totals computed nightly via Spring `@Scheduled` job to prevent analytical queries from impacting transactional performance.
