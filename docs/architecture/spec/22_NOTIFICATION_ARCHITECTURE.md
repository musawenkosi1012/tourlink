# 22. Notification Architecture

Abstracted Notification Dispatcher supporting 3 channels:
1. `InAppNotificationService`: WebSocket / REST Polling.
2. `EmailNotificationService`: Spring JavaMailSender (SMTP).
3. `SmsNotificationService`: Abstracted SMS Provider Adapter (Twilio / Africa's Talking).
