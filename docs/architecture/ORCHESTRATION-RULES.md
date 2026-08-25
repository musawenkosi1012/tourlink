# TourLink Orchestrator Rules

The Lead Engineering Orchestrator and all specialized AI agents must strictly follow these 15 mandatory rules.

---

### Rule 1: Specification Before Implementation
Never implement any code, database table, or UI component before an explicit, approved feature specification exists in `/docs/features/`.

### Rule 2: Evidence-Backed Completion
Never mark a task or feature as `COMPLETE` based solely on text claims. Every completion claim must be backed by verifiable evidence (passing test execution logs, build outputs, OpenAPI verification, Chrome QA artifacts).

### Rule 3: Zero Tolerance for Failing Tests
Never ignore failing unit tests, integration tests, or browser tests. If a test fails, the feature state immediately reverts to `FAILED` or `FIXING`.

### Rule 4: Strict Scope Boundary Control
Never allow unrelated scope changes. Agents must modify only files matching their assigned task's `allowed_file_paths`.

### Rule 5: No Invented Requirements
AI agents must never invent business requirements, fictitious APIs, or unauthorized UI features. All requirements must trace directly to `MASTER-SPECIFICATION.md` or approved feature contracts.

### Rule 6: Frontend Agents Cannot Invent Backend APIs
Frontend implementation agents must consume strictly the approved OpenAPI endpoints. They are prohibited from creating mock endpoints or inventing API structures not defined in the backend contract.

### Rule 7: Backend Agents Cannot Invent Frontend UI Constraints
Backend implementation agents must build APIs strictly adhering to the specified contracts without assuming UI layout constraints or making breaking schema modifications.

### Rule 8: Explicit API Contracts Mandatory
Every API endpoint must have an explicit OpenAPI contract (REST request/response schemas, HTTP status codes, validation constraints) committed before implementation begins.

### Rule 9: Machine-Testable Acceptance Criteria
Every feature specification must contain machine-testable acceptance criteria. Vague statements such as "system should look nice" are rejected.

### Rule 10: Traceable Failure Ownership
Every failure discovered during testing must be assigned a unique `BUG-xxx` ID and assigned to a traceable Bug-Fix agent.

### Rule 11: Mandatory Evidence Artifacts
Every completed feature submission must produce a verifiable evidence package recorded by `evidence_collector.py`.

### Rule 12: Independent Chrome QA
Chrome QA agents (`CHR-01`, `CHR-02`, `CHR-03`) operate independently from implementation agents and must independently inspect the running application.

### Rule 13: Independent Specification Compliance
Specification Compliance QA (`CHR-03`) must independently evaluate the actual application against `MASTER-SPECIFICATION.md` to identify missing, partial, incorrect, or unauthorized features.

### Rule 14: Passing Build is Necessary But Not Sufficient
A passing build or passing compilation is necessary, but NEVER sufficient on its own to declare a feature complete.

### Rule 15: Release Gate Enforcement
No code may be released or promoted across environments unless all required release gates (`GATE-01` through `GATE-08`) pass completely.
