# TourLink Dependency Graph & Parallel Execution Architecture

This document defines the feature dependency graph (Directed Acyclic Graph) for TourLink and the parallel execution rules enforced by `dependency_engine.py`.

---

## 1. Graph Visual Representation (MVP Stack)

```mermaid
graph TD
    F001["FEATURE-001: Core Architecture & DB"] --> F002["FEATURE-002: Auth & Security"]
    F001 --> F006["FEATURE-006: PostGIS Spatial Engine"]
    
    F002 --> F003["FEATURE-003: Roles & Tenants"]
    F002 --> F004["FEATURE-004: Tourist Profile"]
    F002 --> F013["FEATURE-013: AI Gateway Core"]
    
    F003 --> F005["FEATURE-005: Business Onboarding"]
    
    F005 --> F008["FEATURE-008: Accommodation Listings"]
    F005 --> F009["FEATURE-009: Restaurant Listings"]
    F005 --> F010["FEATURE-010: Activity Listings"]
    F005 --> F011["FEATURE-011: Transport Listings"]
    
    F006 --> F007["FEATURE-007: Destination Discovery"]
    F006 --> F008
    F006 --> F009
    F006 --> F010
    F006 --> F011
    
    F008 --> F012["FEATURE-012: Business Profile View"]
    F009 --> F012
    F010 --> F012
    F011 --> F012
    
    F007 --> F014["FEATURE-014: AI Tool Calling & RAG"]
    F008 --> F014
    F009 --> F014
    F010 --> F014
    F011 --> F014
    F013 --> F014
    
    F014 --> F015["FEATURE-015: AI Itinerary Generator"]
    F015 --> F016["FEATURE-016: AI Budget Optimizer"]
    F015 --> F017["FEATURE-017: Interactive Itinerary View"]
```

---

## 2. Parallel Execution Batches
The Orchestrator dispatches feature development in topological execution batches. Features within the same batch have zero inter-dependencies and are executed simultaneously by parallel agents in isolated worktrees.

### Batch 1 (Foundation):
- `FEATURE-001` (Core Platform & Database Setup)

### Batch 2 (Identity & Spatial Base):
- `FEATURE-002` (Auth & Security)
- `FEATURE-006` (PostGIS Spatial Engine)

### Batch 3 (Tenant & Discovery):
- `FEATURE-003` (Roles & Tenant Isolation)
- `FEATURE-004` (Tourist Profile Management)
- `FEATURE-007` (Destination Discovery & Maps)
- `FEATURE-013` (AI Intent Parsing Gateway)

### Batch 4 (Business Onboarding):
- `FEATURE-005` (Business Onboarding & Verification)

### Batch 5 (Listings - Fully Parallelized):
- `FEATURE-008` (Accommodation Listings)
- `FEATURE-009` (Restaurant Listings)
- `FEATURE-010` (Activity Listings)
- `FEATURE-011` (Transport Listings)

### Batch 6 (Aggregation & AI Grounding):
- `FEATURE-012` (Business Profile Views)
- `FEATURE-014` (AI Tool Calling & RAG Integration)

### Batch 7 (AI Itinerary & Budget Optimization):
- `FEATURE-015` (AI Automated Itinerary Generator)

### Batch 8 (Trip Output & Presentation):
- `FEATURE-016` (AI Budget & Cost Optimizer)
- `FEATURE-017` (Interactive Itinerary View & Export)

---

## 3. Dependency Validation Rules
1. **No Cycle Rule**: Cycles in the graph are prohibited. `dependency_engine.py` runs cycle detection before any dispatch.
2. **Lock-Step Promotion**: Downstream features remain locked in `PLANNED` until every parent dependency node reaches `COMPLETE`.
3. **Workspace Isolation**: Each feature in a parallel batch receives an isolated git worktree / workspace branch (`agent/BT-xxx`, `agent/FE-xxx`).
