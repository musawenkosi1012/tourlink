# 05. Package Module Boundaries & ArchUnit Isolation Rules

Enforces strict modular monolith package boundaries inside Spring Boot to prevent circular dependencies or accidental architecture drift.

---

## 1. Package Isolation Matrix

```
com.tourlink.
├── core             (Base configurations, Security Filters, Shared Exceptions)
├── auth             (Depends on: core)
├── destination      (Depends on: core)
├── tenant           (Depends on: core, auth)
├── listing          (Depends on: core, tenant, destination)
├── ai               (Depends on: core, destination, listing)
├── itinerary        (Depends on: core, auth, listing, ai)
└── analytics        (Depends on: core, itinerary)
```

---

## 2. Forbidden Dependency Rules
1. `core` MUST NOT depend on any domain package.
2. `destination` MUST NOT depend on `listing`, `ai`, or `itinerary`.
3. `listing` MUST NOT depend on `ai` or `itinerary`.
4. Controllers MUST NOT access `repositories` or `persistence` directly (MUST route via Application Services).
5. Frontend components MUST NOT call database endpoints directly.
