# 04. TourLink User Journeys

## 1. Tourist End-to-End Travel Journey

```
[First-Open] ──► [Guest Discovery / Search] ──► [Natural-Language Query] ──► [AI Itinerary Generation] 
     │
     ▼
[Profile Setup / Auth] ──► [Interactive Itinerary Customization] ──► [Trip Cost Calculation] ──► [Business Inquiry / Booking]
```

### Stage 1: First-Open & Discovery (Guest Mode Available)
1. Tourist lands on TourLink web application.
2. Immediate value proposition visible: "Discover Zimbabwe's Tourism Ecosystem & Plan AI-Optimized Journeys."
3. Tourist can immediately browse spatial destination maps (Victoria Falls, Kariba, Nyanga, Matobo) or execute natural-language searches without registering.

### Stage 2: Natural-Language Search & AI Planning
1. Tourist types prompt: *"Find me a cheap 3-day wildlife trip from Bulawayo."*
2. AI Gateway parses intent: Origin: Bulawayo, Duration: 3 Days, Preference: Wildlife, Budget: Cheap.
3. System queries verified PostGIS database for destinations near Bulawayo (Matobo National Park, Chipangali Wildlife Orphanage).
4. System retrieves listed prices for lodges, activities (rhino tracking), and transport transfers.
5. System returns a structured, cost-calculated 3-day itinerary with exact price breakdowns.

### Stage 3: Itinerary Customization & Export
1. Tourist saves itinerary (prompts registration/login).
2. Tourist adjusts items (swaps lodge, adds a restaurant). Total cost updates deterministically.
3. Tourist exports itinerary to PDF / iCal or sends inquiries directly to listed tourism businesses.

---

## 2. Business Owner Onboarding Journey
1. Business owner registers on TourLink (`ROLE_BUSINESS_OWNER`).
2. Submits organization profile, business registration number, physical address, and operating category.
3. Platform Admin reviews documents and issues **Verified TourLink Badge**.
4. Business owner creates detailed listings (rooms, tours, menus, transport routes) with verified prices.
5. Receives direct tourist inquiries and monitors profile view analytics on the Business Dashboard.
