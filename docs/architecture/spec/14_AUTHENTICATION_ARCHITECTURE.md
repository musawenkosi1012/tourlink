# 14. Authentication Architecture (Spring Security + JWT)

## 1. Token Model
- **Access Token**: Short-lived stateless JWT (15-minute expiry) sent in `Authorization: Bearer <token>` header. Signed using HMAC-SHA512.
- **Refresh Token**: Long-lived token (7-day expiry) stored in an `HttpOnly`, `Secure`, `SameSite=Strict` HTTP cookie.

## 2. JWT Claims Payload
```json
{
  "sub": "u-9842-uuid",
  "email": "tourist@example.com",
  "roles": ["ROLE_TOURIST"],
  "tenant_id": "t-1102-uuid",
  "iat": 1771960000,
  "exp": 1771960900
}
```
