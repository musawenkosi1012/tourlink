# TourLink Master Specification

## 1. Product Vision & Positioning
**TourLink** is a Zimbabwe-founded commercial tourism technology startup and national digital tourism innovation platform.

### Core Problem Statement
Zimbabwe possesses world-class tourism destinations, tourist centres, accommodation providers, restaurants, guides, transport providers, and community tourism operators distributed across the country. However, tourism information remains highly fragmented. As a result, many domestic and international tourists leave Zimbabwe without discovering accessible destinations, activities, and local experiences.

### Solution Overview
TourLink unifies the entire Zimbabwean tourism ecosystem into an integrated platform connecting:
- Tourists
- Hotels, Lodges, and Guesthouses
- Restaurants & Culinary Providers
- Tour Guides & Tour Operators
- Transport Providers (Shuttles, Transfers, Car Rentals, Domestic Flights)
- Tourist Centres & Local Attractions
- Community Tourism Operators
- Tourism Authorities & Regulatory Bodies

The platform incorporates an advanced **AI Tourism Intelligence Assistant** capable of understanding natural-language requests and generating personalized, cost-optimized travel itineraries grounded exclusively in verified TourLink tourism data.

---

## 2. Platform Architecture Constraints

### 2.1 Core Architectural Principles
- **Monolith First**: The initial system is built strictly as a **MODULAR MONOLITH**. Microservices are explicitly prohibited unless formally approved by the Lead Engineering Orchestrator.
- **Strict Domain Boundaries**: High cohesion and low coupling between domain packages (`auth`, `tourist`, `business`, `listings`, `itinerary`, `ai`, `marketplace`, `authority`, `admin`).
- **Data Veracity & Anti-Hallucination**: AI services must never fabricate prices, availability, businesses, or destinations. All AI recommendations must query backend verified databases via API tools or RAG grounding.

### 2.2 Technology Stack
- **Frontend**: React + TypeScript (Vanilla CSS, Modern Responsive UI, SPA)
- **Backend**: Java + Spring Boot (JDK 17+/21)
- **Database**: PostgreSQL with PostGIS spatial extensions
- **Caching & Session**: Redis
- **Authentication & Security**: Spring Security + JWT (Stateless, RBAC)
- **AI Gateway**: External AI Provider API integrated via structured Tool Calling / Function Calling & RAG Grounding
- **Maps & Location**: External Maps API (Geocoding, Routing, Distance Matrix)
- **Payments**: External Payment Gateways (Multi-currency, EcoCash, ZimSwitch, Card)
- **Infrastructure & Containerization**: Docker & Docker Compose
- **API Standard**: RESTful APIs documented via OpenAPI 3.0 specs

---

## 3. AI Architecture & Grounding Rules

### 3.1 AI Processing Pipeline
```
User Natural-Language Request
        │
        ▼
   AI Gateway
        │
        ▼
Intent & Task Detection
        │
        ▼
Tool Calling Execution (TourLink REST APIs)
  ├── searchDestinations()
  ├── searchBusinesses()
  ├── searchAccommodation()
  ├── searchActivities()
  ├── searchTransport()
  ├── getPrices()
  ├── calculateDistance()
  └── calculateTripCost()
        │
        ▼
Verified TourLink Database Querying
        │
        ▼
AI Reasoning & Itinerary Optimization
        │
        ▼
Structured JSON Response (Itinerary & Cost Breakdown)
        │
        ▼
Frontend Rendering
```

---

## 4. Master Feature Domain Classification (~95 Domains Across 12 Pillars)

### Pillar 1: Platform Foundation
- Platform Architecture & Modular Core
- Multi-currency Support (USD, ZiG)
- Internationalization & Local Language Support
- System Configuration & Feature Toggling
- Audit Logging & System Telemetry

### Pillar 2: Authentication & Identity
- Tourist Registration & Login
- Tourism Business Owner Auth & Verification
- Multi-factor Authentication (MFA)
- OAuth2 Social Sign-In
- Role-Based Access Control (RBAC) & Tenant Isolation

### Pillar 3: Tourist Experience
- Destination Discovery & Spatial Maps (Victoria Falls, Kariba, Nyanga, Great Zimbabwe, Hwange, Mana Pools, Matobo, etc.)
- Advanced Multi-Criteria Search & Filtering
- Business & Listing Profiles
- Tourist Reviews, Ratings & Verified Feedback
- Saved Destinations & Wishlists

### Pillar 4: AI Tourism Intelligence
- Natural Language Travel Request Processing
- Automated Multi-Day Itinerary Generation
- AI Budget & Cost Optimization
- Real-Time Preference-Based Itinerary Adjustments
- RAG & Tool Calling Integration

### Pillar 5: Itinerary & Trip Management
- Interactive Itinerary Builder
- Route Optimization & Spatial Distance Calculations
- Multi-Tourist Collaborative Trip Planning
- Offline Itinerary Export (PDF / iCal)
- Real-time Trip Execution Tracker

### Pillar 6: Tourism Business Ecosystem
- Business Onboarding & Verification Workflow
- Accommodation Listing Management (Hotels, Lodges, Guesthouses)
- Activity & Experience Listing Management
- Tour Guide Profile & Booking Setup
- Restaurant & Culinary Listing Setup
- Transport Service Listing Management

### Pillar 7: Tourism Centres & Destinations
- Regional Tourist Centre Portals
- Attraction Management & Virtual Tours
- Community Tourism Operator Hubs
- Cultural & Heritage Trail Mapping
- Local Event & Festival Calendars

### Pillar 8: Marketplace & Transactions
- Unified Booking Engine (Accommodation, Activities, Transport)
- Real-time Availability Engine
- Shopping Cart & Multi-item Booking
- Payment Gateway Integration (EcoCash, Card, International Payments)
- Invoice & Booking Confirmation Management

### Pillar 9: Communication
- Tourist-to-Business In-App Messaging
- Automated Booking Notifications (SMS, Email, Push)
- AI Concierge Live Chat
- Emergency Contact & Tourist Safety Alerts

### Pillar 10: Tourism Authority Intelligence
- Tourism Analytics & Visitor Flow Dashboard
- Economic Impact & Expenditure Tracking
- Regional Visitor Statistics Reporting
- Regulatory Compliance Monitoring

### Pillar 11: Administration & Trust
- Platform Admin Dashboard
- Content Moderation & Fake Review Detection
- Verification & Badge Issuer System
- Platform Financial Reconciliation & Commission Engine

### Pillar 12: Platform Intelligence & Reliability
- PostGIS Spatial Indexing & Geospatial Queries
- High-Performance Caching Layer (Redis)
- Automated Backup & Disaster Recovery
- End-to-End System Performance Monitoring

---

## 5. Non-Functional Requirements
- **Performance**: Sub-200ms REST API response time for p95 requests (excluding external AI generation).
- **Geospatial Precision**: PostGIS spatial queries must support radius search, bounding box, and distance matrix optimization.
- **Security**: OWASP Top 10 compliance, encrypted secrets, JWT expiry with refresh tokens, spatial privacy guards.
- **Reliability**: Graceful degradation when external Maps/AI APIs are unavailable.
