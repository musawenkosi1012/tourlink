# 19. Domain Event Architecture

Uses Spring `@EventListener` and `@TransactionalEventListener` for in-process asynchronous event processing.

---

## Core Domain Events
- `BusinessVerifiedEvent`: Dispatched when Admin approves organization verification document. Triggers badge update & email notification.
- `InquirySubmittedEvent`: Dispatched when tourist sends itinerary inquiry. Triggers SMS alert to business owner.
- `PriceUpdatedEvent`: Dispatched when business updates listing price. Triggers price freshness timestamp update.
