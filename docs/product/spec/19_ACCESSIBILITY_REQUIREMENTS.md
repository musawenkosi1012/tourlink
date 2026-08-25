# 19. Accessibility Requirements (WCAG 2.1 AA)

## 1. Core Accessibility Standards
- **Keyboard Navigation**: All interactive elements (buttons, inputs, modals, navigation cards) must be 100% operable via keyboard (`Tab`, `Enter`, `Space`, `Esc`).
- **Screen Reader Compatibility**: Semantic HTML5 tags (`<main>`, `<nav>`, `<header>`, `<article>`), ARIA labels (`aria-label`, `aria-expanded`, `aria-live` for AI generation loading states).
- **Color Contrast Ratio**: Minimum 4.5:1 text-to-background contrast ratio for standard text; 3:1 for large headings.
- **Accessible Maps Alternative**: Interactive maps MUST provide a structured list view fallback for screen reader users.
