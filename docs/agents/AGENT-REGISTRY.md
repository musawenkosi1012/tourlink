# TourLink Agent Registry

This document lists all active and logical AI agent roles in the TourLink Development Ecosystem.

---

## 1. Core Logical Agent Types

| Agent Type | ID Pattern | Primary Responsibility | Worktree Boundary |
|---|---|---|---|
| **Master Orchestrator** | `MO-001` | Global Project Authority, Dependency Enforcement, Gatekeeper | Root project |
| **Product Architect** | `PA-001` | Feature Specifications, User Stories, Acceptance Criteria | `/docs/product/`, `/docs/features/` |
| **Backend Architect** | `BA-001` | Spring Boot Architecture, OpenAPI Contracts, DB Schemas | `/docs/architecture/`, `/docs/contracts/` |
| **Frontend Architect** | `FA-001` | React Architecture, Design System, UX Standards | `/docs/architecture/`, `/docs/ui/` |
| **Backend Implementation** | `BT-xxx` | Feature-specific Spring Boot code & unit tests | `src/backend/src/main/.../feature_xxx/` |
| **Frontend Implementation** | `FE-xxx` | Feature-specific React components & RTL tests | `src/frontend/src/features/feature_xxx/` |
| **Feature Tester** | `FT-xxx` | Dedicated Feature Acceptance Criteria Verification | `tests/features/feature_xxx/` |
| **Integration Tester 01** | `INT-01` | REST & OpenAPI Contract Integration Testing | `tests/integration/api/` |
| **Integration Tester 02** | `INT-02` | Database, PostGIS & Redis Cache Integration | `tests/integration/database/` |
| **Integration Tester 03** | `INT-03` | AI Gateway Grounding & Tool Calling Verification | `tests/integration/ai/` |
| **Integration Tester 04** | `INT-04` | Spring Security, JWT, Tenant Isolation Verification | `tests/integration/security/` |
| **Integration Tester 05** | `INT-05` | End-to-End Business Workflow Journey Verification | `tests/integration/e2e/` |
| **Chrome Functional QA** | `CHR-01` | Automated End-to-End Browser UI Flow Verification | `tests/chrome/functional/` |
| **Chrome Visual/UI QA** | `CHR-02` | Responsive Design, Breakpoints & Visual Layout QA | `tests/chrome/visual/` |
| **Chrome Spec Compliance QA**| `CHR-03` | Master Spec vs Implementation Diff Verification | `tests/chrome/compliance/` |
| **Backend Bug-Fix Agent** | `BUG-FIX-BE` | Targeted Backend Defect Resolution | Isolated fix worktree |
| **Frontend Bug-Fix Agent** | `BUG-FIX-FE` | Targeted Frontend Defect Resolution | Isolated fix worktree |
| **Documentation Agent** | `DOC-001` | Architecture, API, Decisions & Setup Docs | `/docs/` |

---

## 2. Agent Registration Schema
Each agent entry in `orchestration/schemas/agent_schema.json` requires:
```json
{
  "agent_id": "BT-001",
  "agent_type": "BACKEND_IMPLEMENTATION",
  "specialisation": "Platform Core & DB Architecture",
  "current_task": "TASK-BE-001",
  "status": "PLANNED",
  "dependencies": [],
  "workspace": "worktrees/agent-BT-001",
  "files_owned": ["src/backend/src/main/java/com/tourlink/core/**"],
  "test_scope": "mvn test -Dtest=CorePlatformTest",
  "created_at": "2026-08-25T20:00:00Z",
  "updated_at": "2026-08-25T20:00:00Z"
}
```

---

## 3. Agent State Rules
1. An agent cannot start work until its status transitions from `READY` to `ASSIGNED` and then `IN_PROGRESS`.
2. An agent in `FAILED` state must relinquish its file locks to a assigned `BUG-FIX` agent.
3. No agent except `MO-001` (Master Orchestrator) may modify global project architecture files or release gates.
