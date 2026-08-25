# 01. C4 Level 1: System Context Architecture

## 1. Context Diagram
The System Context diagram positions TourLink relative to its external users and external technical ecosystem interfaces.

```mermaid
graph TD
    Tourist["Tourist (Domestic / International)"]
    Business["Tourism Business Owner / Operator"]
    Authority["Tourism Authority / Regulator"]
    TouristCentre["Physical Tourist Centre Hub"]

    subgraph TourLink Platform ["TourLink Platform Boundary"]
        TourLink["TourLink System Architecture (Modular Monolith)"]
    end

    ExternalAI["External AI Provider API (Gemini / OpenAI)"]
    ExternalMaps["External Maps API"]
    ExternalPayments["External Payment API (EcoCash / Card)"]

    Tourist ──►|Browses, Searches, Generates Itineraries| TourLink
    Business ──►|Onboards, Lists Services, Manages Profile| TourLink
    Authority ──►|Views Demand Analytics & Flow Reports| TourLink
    TouristCentre ──►|Curates Regional Attractions & Routes| TourLink

    TourLink ──►|Provider Abstraction Tool Calling & Grounding| ExternalAI
    TourLink ──►|Geocoding & Spatial Routing| ExternalMaps
    TourLink ──►|Transaction Processing| ExternalPayments
```

---

## 2. External System Interfaces
- **External AI Provider API**: Interfaced via backend AI Gateway abstraction layer. Access token/keys protected in backend environment.
- **External Maps API**: Provides geocoding, tile rendering, and spatial routing inputs.
- **External Payment API**: Handles multi-currency transactions (USD / EcoCash) via webhook callbacks.
