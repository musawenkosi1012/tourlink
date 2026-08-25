# 24. Audit Logging Architecture

Tamper-resistant audit trail stored in `audit_logs` table recording:
- `actor_id` (User ID / Admin ID)
- `action` (e.g. `BIZ_VERIFIED`, `PRICE_UPDATED`, `ROLE_CHANGED`)
- `resource_id` (Entity ID)
- `timestamp` (TIMESTAMPTZ)
- `ip_address`
- `metadata` (JSONB diff)
