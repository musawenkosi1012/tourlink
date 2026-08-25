# 18. Notification System Requirements

## 1. Multi-Channel Dispatch Architecture
TourLink supports 3 primary notification dispatch channels:
- **In-App Toast & Drawer Notifications**: Real-time WebSocket / polling alerts inside React SPA.
- **Email Notifications**: Transactional HTML emails sent via SMTP (Inquiry receipt, Account verification status).
- **SMS Notifications**: Local SMS notifications for business owners in low-bandwidth areas (New inquiry alert).

## 2. Notification Events
- `EVENT_BIZ_VERIFIED`: Triggered when Admin approves business organization document.
- `EVENT_INQUIRY_RECEIVED`: Triggered when tourist sends itinerary inquiry to business.
- `EVENT_PRICE_ALERT`: Triggered when a saved wishlist destination updates listing prices.
