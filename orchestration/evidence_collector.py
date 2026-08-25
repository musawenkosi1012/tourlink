"""
Evidence Collector Module for TourLink Orchestration.
Validates completion evidence submissions before allowing state transitions.
"""

from typing import Dict, List, Any
import fnmatch

class EvidenceValidationError(ValueError):
    """Raised when an evidence package fails validation."""
    pass


class EvidenceCollector:
    @staticmethod
    def validate_evidence(evidence: Dict[str, Any], task_contract: Dict[str, Any]) -> bool:
        """
        Validates an evidence submission against task requirements and strict quality gates.
        """
        # Check required fields
        required_fields = ["task_id", "feature_id", "agent_id", "files_changed", "build_status", "tests_executed", "tests_passed", "tests_failed"]
        for field in required_fields:
            if field not in evidence:
                raise EvidenceValidationError(f"Evidence missing required field: '{field}'")

        # 1. Check Task & Feature ID match
        if evidence["task_id"] != task_contract.get("task_id"):
            raise EvidenceValidationError(f"Task ID mismatch: expected '{task_contract.get('task_id')}', got '{evidence['task_id']}'")

        # 2. Check build status
        if evidence["build_status"] != "SUCCESS":
            raise EvidenceValidationError(f"Build status must be 'SUCCESS', but was '{evidence['build_status']}'")

        # 3. Check test failure count
        if evidence.get("tests_failed", 0) > 0:
            raise EvidenceValidationError(f"Evidence contains {evidence['tests_failed']} failing tests. Zero failures permitted.")

        # 4. Check tests executed count
        if evidence.get("tests_executed", 0) <= 0:
            raise EvidenceValidationError("Evidence indicates zero tests were executed. Tests are mandatory.")

        # 5. Check allowed file path boundaries
        allowed_patterns = task_contract.get("allowed_file_paths", [])
        if allowed_patterns:
            for file_path in evidence.get("files_changed", []):
                matched = any(fnmatch.fnmatch(file_path, pattern) or file_path.startswith(pattern.replace("/**", "")) for pattern in allowed_patterns)
                if not matched:
                    raise EvidenceValidationError(
                        f"Unauthorized file change: '{file_path}' does not match allowed task boundaries: {allowed_patterns}"
                    )

        # 6. Check required evidence artifacts (e.g. Chrome QA artifacts, API verification)
        required_evidence_types = task_contract.get("required_evidence", [])
        for req in required_evidence_types:
            if req == "chrome_qa_artifacts" and not evidence.get("chrome_qa_artifacts"):
                raise EvidenceValidationError("Task contract requires 'chrome_qa_artifacts' but none were provided.")
            if req == "api_verification" and evidence.get("api_verification_status") != "PASSED":
                raise EvidenceValidationError("Task contract requires 'api_verification' but status was not 'PASSED'.")

        return True
