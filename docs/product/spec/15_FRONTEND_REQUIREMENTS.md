# 15. Frontend Architecture & UX Standards

Target Technology: **React + TypeScript (Vanilla CSS, Modern Responsive UI)**.

---

## 1. UX Design & Aesthetic Principles
- **Modern Responsive Design**: Dark mode support, smooth gradients, subtle micro-animations, glassmorphism card surfaces.
- **Typography**: Google Fonts (Inter / Outfit) for high legibility across mobile & desktop.
- **Zero Placeholders**: Demo images generated via `generate_image` or high-resolution Zimbabwean destination photography assets.

---

## 2. Component Layout Hierarchy
```
src/frontend/
├── src/
│   ├── components/       # Shared UI design tokens (Button, Card, Modal, Input, Badge)
│   ├── features/
│   │   ├── auth/         # Login, Register, JWT Token state
│   │   ├── discovery/    # Destination maps, Spatial radius search
│   │   ├── listings/     # Lodge, Restaurant, Tour, Transport details
│   │   ├── ai_planner/   # Natural-language search input, Itinerary view
│   │   ├── business/     # Business Dashboard, Onboarding, Listing management
│   │   └── admin/        # Admin Verification & Moderation portal
│   ├── hooks/            # Custom React hooks (useAuth, useSpatialSearch, useItinerary)
│   ├── services/         # Axios API client, OpenAPI typescript bindings
│   └── App.tsx           # React Router v6 routing layout
```

---

## 3. Responsive Breakpoints
- **Mobile**: $< 640\text{px}$ (Stacked card layout, bottom navigation drawer).
- **Tablet**: $640\text{px} - 1024\text{px}$ (2-column layout).
- **Desktop**: $> 1024\text{px}$ (Side-by-side interactive PostGIS map view + list panel).
