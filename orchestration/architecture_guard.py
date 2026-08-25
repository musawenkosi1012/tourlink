"""
Architecture Guard Module for TourLink Orchestration.
Enforces ARCH-001 invariants and detects architecture drift between approved architecture and actual codebase.
"""

from typing import Dict, List, Any

class ArchitectureDefectError(ValueError):
    """Raised when an architectural invariant is violated."""
    pass


class ArchitectureGuard:
    INVARIANTS = [
        "ARCH-001-A: Controllers must not contain business logic.",
        "ARCH-001-B: Repositories must not contain UI logic.",
        "ARCH-001-C: Frontend must not access the database directly.",
        "ARCH-001-D: AI components must not directly write to persistent storage.",
        "ARCH-001-E: External APIs must pass through controlled services.",
        "ARCH-001-F: Security checks must exist at protected boundaries."
    ]

    @staticmethod
    def audit_code_architecture(file_path: str, code_snippet: str) -> bool:
        """
        Audits code snippet for ARCH-001 invariant violations.
        """
        if "Controller" in file_path and ("jdbcTemplate" in code_snippet or "repository.save" in code_snippet):
            raise ArchitectureDefectError(f"ARCH-001-A Violation in '{file_path}': Business/DB logic found in Controller.")

        if "src/frontend" in file_path and ("jdbc:" in code_snippet or "SELECT * FROM" in code_snippet):
            raise ArchitectureDefectError(f"ARCH-001-C Violation in '{file_path}': Direct DB access pattern in Frontend.")

        if "ai" in file_path.lower() and "entityManager.persist" in code_snippet:
            raise ArchitectureDefectError(f"ARCH-001-D Violation in '{file_path}': Direct persistence write in AI service.")

        return True
