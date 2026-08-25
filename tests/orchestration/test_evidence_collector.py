import unittest
from orchestration.evidence_collector import EvidenceCollector, EvidenceValidationError

class TestEvidenceCollector(unittest.TestCase):
    def setUp(self):
        self.task_contract = {
            "task_id": "TASK-BE-001",
            "feature_id": "FEATURE-001",
            "assigned_agent": "BT-001",
            "allowed_file_paths": ["src/backend/src/main/java/com/tourlink/core/**"],
            "required_evidence": ["api_verification"]
        }

        self.valid_evidence = {
            "task_id": "TASK-BE-001",
            "feature_id": "FEATURE-001",
            "agent_id": "BT-001",
            "files_changed": ["src/backend/src/main/java/com/tourlink/core/CoreConfig.java"],
            "build_status": "SUCCESS",
            "tests_executed": 5,
            "tests_passed": 5,
            "tests_failed": 0,
            "api_verification_status": "PASSED"
        }

    def test_valid_evidence_passes(self):
        self.assertTrue(EvidenceCollector.validate_evidence(self.valid_evidence, self.task_contract))

    def test_build_failure_rejection(self):
        bad_evidence = dict(self.valid_evidence)
        bad_evidence["build_status"] = "FAILURE"
        with self.assertRaises(EvidenceValidationError):
            EvidenceCollector.validate_evidence(bad_evidence, self.task_contract)

    def test_failing_tests_rejection(self):
        bad_evidence = dict(self.valid_evidence)
        bad_evidence["tests_failed"] = 1
        with self.assertRaises(EvidenceValidationError):
            EvidenceCollector.validate_evidence(bad_evidence, self.task_contract)

    def test_unauthorized_file_path_rejection(self):
        bad_evidence = dict(self.valid_evidence)
        bad_evidence["files_changed"] = ["src/frontend/src/App.tsx"]
        with self.assertRaises(EvidenceValidationError):
            EvidenceCollector.validate_evidence(bad_evidence, self.task_contract)

if __name__ == "__main__":
    unittest.main()
