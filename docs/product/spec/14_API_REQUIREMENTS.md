# 14. API Contracts & REST Architecture

RESTful API specification documented in OpenAPI 3.0 standard. Base URL: `/api/v1`.

---

## Endpoint Inventory

### Auth Domain (`/api/v1/auth`)
- `POST /register`: Registers user account. Returns `201 Created`.
- `POST /login`: Authenticates user. Returns `200 OK` with JWT access token.
- `POST /refresh`: Refreshes expired JWT using HTTP-only cookie. Returns `200 OK`.

### Destination Domain (`/api/v1/destinations`)
- `GET /`: Lists all destinations with pagination (`page`, `size`).
- `GET /{id}`: Retrieves single destination details by UUID.
- `GET /nearby`: PostGIS radius search (`lat`, `lng`, `radiusKm`). Returns `200 OK` array.

### Business & Listings Domain (`/api/v1/businesses`, `/api/v1/listings`)
- `POST /businesses`: Creates business onboarding application (`ROLE_BUSINESS_OWNER`).
- `GET /businesses/{id}`: Retrieves public business profile & listed services.
- `GET /listings/search`: Multi-criteria search (`category`, `maxPrice`, `destinationId`).

### AI Gateway Domain (`/api/v1/ai`)
- `POST /parse-intent`: Parses natural language prompt into intent JSON.
- `POST /generate-itinerary`: Executes AI Tool Calling & RAG grounding, returning structured 3-day itinerary JSON.

### Itinerary Domain (`/api/v1/itineraries`)
- `POST /`: Saves user customized itinerary (`ROLE_TOURIST`).
- `GET /{id}`: Retrieves itinerary details and day-by-day item breakdown.
- `GET /{id}/export/pdf`: Generates printable PDF summary of itinerary.
