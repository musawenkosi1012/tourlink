# 09. Deterministic Business Rules

Business rules are enforced strictly via application code (Spring Boot services), never hidden inside LLM prompts.

## 1. Pricing & Currency Rules
- **Rule BR-PRICE-01**: Base listing prices are stored in USD. Currency conversion to ZiG (Zimbabwe Gold) uses the daily official central bank exchange rate fetched via backend job.
- **Rule BR-PRICE-02**: Total trip cost calculations must sum exact item prices deterministically. AI is prohibited from estimating arbitrary total numbers.
- **Rule BR-PRICE-03**: Price freshness must be tracked via `price_last_updated_at`. Prices older than 90 days display a "Price Pending Verification" badge.

## 2. Business Verification & Ownership Rules
- **Rule BR-VERIF-01**: Only accounts with verified organization documentation receive the **Verified TourLink Badge** (`is_verified = true`).
- **Rule BR-VERIF-02**: A business owner (`ROLE_BUSINESS_OWNER`) can edit ONLY listings belonging to their organization tenant (`tenant_id == user.tenant_id`). Cross-tenant modification returns HTTP 403 Forbidden.

## 3. Booking & Inquiry Rules
- **Rule BR-INQ-01**: Inquiries sent from an itinerary dispatch notification to a business owner.
- **Rule BR-INQ-02**: Unverified businesses can receive inquiries, but tourists are displayed a warning modal: "Unverified Business: Exercise standard caution."

## 4. AI Grounding & Anti-Hallucination Rules
- **Rule BR-AI-01**: Every item (destination, lodge, activity, transport) presented in an AI itinerary MUST have a valid foreign key referencing a verified database record (`destination_id`, `business_id`, `listing_id`).
- **Rule BR-AI-02**: If zero verified lodging options exist for a target destination, the AI must output a structured fallback notice: "No listed accommodation available in database for this region." It must NEVER fabricate a lodge name.
