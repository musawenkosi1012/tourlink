# 03. C4 Level 3: Component Architecture

## 1. Spring Boot Monolith Internal Component Diagram

```mermaid
graph TD
    subgraph Spring Boot Backend ["Spring Boot Monolith (Port 8080)"]
        SecurityComponent["Spring Security & JWT Filter"]
        
        AuthController["Auth REST Controller"]
        DestinationController["Destination REST Controller"]
        BusinessController["Business REST Controller"]
        AIController["AI Gateway REST Controller"]

        AuthService["Auth Application Service"]
        DestinationService["Destination Application Service"]
        BusinessService["Business Application Service"]
        AIGatewayService["AI Gateway Application Service"]
        ItineraryOptimizer["Itinerary & Cost Optimizer Engine"]

        UserRepository["User JPA Repository"]
        DestinationRepository["Destination PostGIS Repository"]
        ListingRepository["Listing PostGIS Repository"]

        PostgresDB[("PostgreSQL + PostGIS")]
        AIProvider["External AI Provider API"]
    end

    SecurityComponent ──► AuthController
    SecurityComponent ──► DestinationController
    SecurityComponent ──► BusinessController
    SecurityComponent ──► AIController

    AuthController ──► AuthService
    DestinationController ──► DestinationService
    BusinessController ──► BusinessService
    AIController ──► AIGatewayService

    AIGatewayService ──► DestinationService
    AIGatewayService ──► BusinessService
    AIGatewayService ──► ItineraryOptimizer
    AIGatewayService ──►|HTTPS Tool Call| AIProvider

    AuthService ──► UserRepository
    DestinationService ──► DestinationRepository
    BusinessService ──► ListingRepository

    UserRepository ──► PostgresDB
    DestinationRepository ──► PostgresDB
    ListingRepository ──► PostgresDB
```
