# 03. TourLink User Personas & Ecosystem Roles

The TourLink ecosystem defines 11 distinct user personas and roles managed via Spring Security Role-Based Access Control (RBAC).

---

## Persona Matrix

### 1. Tourist Persona (`ROLE_TOURIST`)
- **Profile**: Domestic Zimbabwean traveler or international inbound tourist seeking seamless travel planning.
- **Goals**: Discover destinations, search naturally, build cost-optimized itineraries, view verified prices, save destinations.
- **Key Pain Points**: Fragmented information, hidden costs, unverified business details, difficulty calculating multi-day trip budgets.

### 2. Tourism Business Owner Persona (`ROLE_BUSINESS_OWNER`)
- **Profile**: Owner or manager of a tourism enterprise operating in Zimbabwe.
- **Goals**: Onboard organization, list services, receive customer inquiries, track profile analytics, manage bookings.
- **Key Pain Points**: Low digital visibility, reliance on expensive third-party OTAs, manual inquiry management.

### 3. Hotel Persona (`ROLE_HOTEL`)
- **Sub-type of Business**: Accommodation provider offering hotel rooms, conference facilities, and dining.
- **Requirements**: Room inventory management, room tier pricing (standard, deluxe, suite), check-in/out policies, amenity tags.

### 4. Lodge Persona (`ROLE_LODGE`)
- **Sub-type of Business**: Safari lodge, game park accommodation, or wilderness camp.
- **Requirements**: All-inclusive package pricing (game drives + meals), seasonal pricing, park fee disclosure, spatial location coordinates.

### 5. Restaurant Persona (`ROLE_RESTAURANT`)
- **Sub-type of Business**: Restaurant, café, or culinary experience provider.
- **Requirements**: Menu categories, average cost per person estimates, operating hours, dietary suitability tags (Halal, Vegetarian).

### 6. Tour Operator Persona (`ROLE_TOUR_OPERATOR`)
- **Sub-type of Business**: Organization managing multi-day tours, group excursions, and safari packages.
- **Requirements**: Tour itinerary listings, group size constraints, pick-up locations, inclusions/exclusions lists.

### 7. Tour Guide Persona (`ROLE_TOUR_GUIDE`)
- **Sub-type of Business / Individual**: Licensed local guide offering specialized walking, cultural, or wildlife tours.
- **Requirements**: Individual profile, accreditation badges, hourly/daily rate structure, language spoken, specialization tags.

### 8. Transport Provider Persona (`ROLE_TRANSPORT_PROVIDER`)
- **Sub-type of Business**: Shuttle service, car rental company, boat charter, or domestic transfer provider.
- **Requirements**: Route pricing (origin-destination matrix), vehicle capacity, luggage limits, hourly charter rates.

### 9. Tourist Centre Persona (`ROLE_TOURIST_CENTRE`)
- **Regional Participant (`ROLE_TOURIST_CENTRE`)**: Physical tourist information hub operating in key regions (Bulawayo, Vic Falls, Mutare, Harare).
- **Requirements**: Regional attraction curation, recommended local routes, visitor assistance logs, physical-to-digital QR bridging.

### 10. Tourism Authority Persona (`ROLE_AUTHORITY`)
- **Regulatory / Government Body (`ROLE_AUTHORITY`)**: Tourism board or regional council monitoring tourism activity.
- **Requirements**: Anonymized demand analytics, regional flow dashboards, economic impact tracking, regulatory compliance checks.

### 11. Platform Administrator Persona (`ROLE_ADMIN`)
- **System Admin (`ROLE_ADMIN`)**: TourLink platform operations team.
- **Requirements**: User management, business verification & badge issuance, content moderation, system health monitoring, audit logs.
