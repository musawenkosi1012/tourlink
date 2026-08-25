# 07. Frontend Architecture (React + TypeScript)

Target Stack: **React 18+ / TypeScript / Vanilla CSS / Vite**.

---

## Architecture Layout

```
src/frontend/src/
├── assets/             # Global CSS design tokens, icons, static images
├── components/         # Shared UI tokens (Button, Card, Modal, Input, Badge, MapView)
├── features/
│   ├── auth/           # Login/Register forms, useAuth hook, JWT storage
│   ├── discovery/      # Spatial map search, Destination cards
│   ├── ai_planner/     # Natural language prompt box, Itinerary view, Export PDF
│   ├── listings/       # Hotel, Lodge, Restaurant, Activity, Transport detail views
│   └── business/       # Business owner dashboard, listing creation forms
├── hooks/              # Custom React hooks (useSpatialSearch, useItinerary)
├── services/           # Axios REST client with JWT Bearer interceptor
└── App.tsx             # React Router v6 layout routes
```

---

## State Management Principles
- **Server State**: Managed via TanStack React Query for caching, automatic re-fetching, and optimistic updates.
- **Local State**: Managed via React `useState` / `useReducer`. No giant Redux store.
- **Auth State**: Stored in React Context backed by secure memory & HTTP-only refresh cookies.
