# 17. Data Privacy & Classification Architecture

## Data Classification Tiers
1. **PUBLIC**: Destinations, verified business profiles, listed prices, operating hours.
2. **INTERNAL**: Platform analytics, system performance logs.
3. **SENSITIVE**: User email, phone number, saved travel history.
4. **HIGHLY_SENSITIVE**: BCrypt password hashes, JWT signing keys, payment provider webhook secrets.

PII (Personally Identifiable Information) is stripped prior to sending queries to external AI APIs.
