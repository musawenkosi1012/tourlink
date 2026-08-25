# TourLink Figma Design System & Wireframe Specification
## Scholastica Innovation Competition — Track A: AI-Powered Visitor Experience

```
============================================================
TOURLINK FIGMA DESIGN SYSTEM SPECIFICATION
VERSION 1.0 — 25-SCREEN MASTER UI LAYOUT
============================================================
```

---

## 1. DESIGN SYSTEM TOKENS

### Color Palette (Zimbabwe-Inspired Modern Ecosystem)
- **Primary Gold**: `#F59E0B` (High Energy, Sunset Warmth, Primary CTA)
- **Primary Hover**: `#D97706`
- **Dark Slate Background**: `#0A0F1D` (Deep Night Sky, High Contrast)
- **Card Glass Background**: `rgba(255, 255, 255, 0.05)`
- **Card Glass Border**: `rgba(255, 255, 255, 0.10)`
- **Success / Verified Emerald**: `#10B981` (Verified Business Badges, Confirmations)
- **Alert Red**: `#EF4444` (Rejections, Warnings)
- **Text Main**: `#F8FAFC` (Pure High Readability)
- **Text Muted**: `#94A3B8` (Secondary Details, Microcopy)

### Typography (Google Fonts: Inter)
- **Display 1**: 32px / 1.2 / Bold (Hero Headlines)
- **Heading 1**: 24px / 1.3 / Bold (Page Titles, Card Headers)
- **Heading 2**: 18px / 1.4 / SemiBold (Section Titles)
- **Body Regular**: 14px / 1.5 / Regular (Content Text)
- **Body Micro**: 12px / 1.4 / Medium (Badges, Metadata)

---

## 2. 25-SCREEN MASTER UI LAYOUT INDEX

Based on the official Figma Master Layout:

| Screen # | Screen Title | Flow / Category | Core Interactive Components |
|---|---|---|---|
| `01` | Landing Page | Public / Hero | Tagline Hero, AI Quick Start, Featured Regions, Category Grid |
| `02` | Explore Zimbabwe | Discovery | Search Bar, Popular Destinations Carousel, Top Experiences |
| `03` | Destination Detail | Discovery | Photo Header, Rating Badge, Top Activities, Map View Button |
| `04` | AI Trip Planner Intro | AI Flow | Mascot Illustration, "Let's plan your perfect trip", Get Started CTA |
| `05` | Planner Preferences (Step 1) | AI Flow | Starting Location Input, Destination Target, Travel Dates |
| `06` | Travellers & Budget (Step 2) | AI Flow | Traveller Stepper (+/-), Budget Counter ($), Travel Style Toggle |
| `07` | AI Generation State | AI Flow | Circular Progress Ring (75%), Step Checklist, Micro-Animations |
| `08` | Generated Itinerary Overview | AI Flow | Day-by-Day Accordion, Total Trip Cost Banner, Map Toggle |
| `09` | Itinerary Day Detail | AI Flow | Daily Activity Cards, Time Slotted Timeline, View on Map |
| `10` | Edit & Customize Itinerary | AI Flow | Add/Remove Activity Buttons, Save Changes, Re-order Drag Handle |
| `11` | Budget Optimisation | AI Flow | Current vs Optimised Comparison ($1,620 -> $1,280), Apply Button |
| `12` | Saved Trip & Wishlist | Tourist Account | Trip Cards, Saved Date, Continue Planning CTA |
| `13` | Select Experience & Activity | Booking Flow | Activity Hero, Rating Stars, Price/Person, Add to Itinerary |
| `14` | Booking Details Input | Booking Flow | Date Picker, Time Selector, Guest Count Input |
| `15` | Booking Cost Summary | Booking Flow | Service Fee Breakdown, Total USD Price, Confirm Booking CTA |
| `16` | Booking Confirmation | Booking Flow | Success Checkmark, Booking ID Reference (TL-2024-0515-0012) |
| `17` | My Trips Dashboard | Tourist Account | Upcoming / Active / Completed Tabs, Trip Status Badges |
| `18` | My Bookings List | Tourist Account | Pending / Confirmed / Past Status Badges, Service Provider Info |
| `19` | Business Dashboard | Business Portal | Total Bookings Counter, Revenue ($), Rating Summary, Recent Bookings |
| `20` | Business Booking Management | Business Portal | Pending Requests, Accept/Reject Action Buttons |
| `21` | Business Profile & Listing Editor | Business Portal | Business Header Image, Service Adder, Pricing & Availability Form |
| `22` | Admin Analytics Dashboard | Admin Portal | Platform Users, Businesses, Total Bookings, Revenue ($12,450) |
| `23` | Business Verification Audit | Admin Portal | Pending Business Approvals, Document Auditor, Verify/Reject CTA |
| `24` | Admin User Management | Admin Portal | User Search, Role Filter, Active Status Toggles |
| `25` | Content & Review Moderation | Admin Portal | Pending Reviews List, Content Report Auditor, Approve/Reject CTA |

---

## 3. UI ARCHITECTURE PRINCIPLE
All React frontend components directly map 1-to-1 with these 25 Figma screen wireframe specs.
