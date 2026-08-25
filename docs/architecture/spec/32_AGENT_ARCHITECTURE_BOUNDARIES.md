# 32. Agent Architecture Boundaries & File Path Locks

Implementation subagents are assigned strict file path patterns and worktrees to prevent concurrent corruption.

- `BT-xxx` (Backend Agents): Restricted to `src/backend/src/main/java/com/tourlink/feature_xxx/**`.
- `FE-xxx` (Frontend Agents): Restricted to `src/frontend/src/features/feature_xxx/**`.
- `DATABASE` (Database Agent): Restricted to `src/backend/src/main/resources/db/changelog/**`.
