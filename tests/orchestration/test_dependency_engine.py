import unittest
from orchestration.dependency_engine import DependencyEngine, DependencyCycleError

class TestDependencyEngine(unittest.TestCase):
    def setUp(self):
        self.nodes = {
            "FEATURE-001": {"dependencies": [], "status": "COMPLETE"},
            "FEATURE-002": {"dependencies": ["FEATURE-001"], "status": "COMPLETE"},
            "FEATURE-006": {"dependencies": ["FEATURE-001"], "status": "COMPLETE"},
            "FEATURE-003": {"dependencies": ["FEATURE-002"], "status": "PLANNED"},
            "FEATURE-007": {"dependencies": ["FEATURE-006"], "status": "PLANNED"},
            "FEATURE-014": {"dependencies": ["FEATURE-003", "FEATURE-007"], "status": "PLANNED"}
        }
        self.engine = DependencyEngine(self.nodes)

    def test_valid_dag(self):
        self.assertTrue(self.engine.validate_dag())

    def test_cycle_detection(self):
        cycle_nodes = {
            "F-A": {"dependencies": ["F-B"], "status": "PLANNED"},
            "F-B": {"dependencies": ["F-C"], "status": "PLANNED"},
            "F-C": {"dependencies": ["F-A"], "status": "PLANNED"}
        }
        engine = DependencyEngine(cycle_nodes)
        with self.assertRaises(DependencyCycleError):
            engine.validate_dag()

    def test_readiness_checks(self):
        self.assertTrue(self.engine.is_feature_ready("FEATURE-003"))
        self.assertTrue(self.engine.is_feature_ready("FEATURE-007"))
        self.assertFalse(self.engine.is_feature_ready("FEATURE-014"))

    def test_parallel_batches(self):
        batches = self.engine.get_parallel_batches()
        self.assertEqual(batches[0], ["FEATURE-001"])
        self.assertEqual(sorted(batches[1]), ["FEATURE-002", "FEATURE-006"])
        self.assertEqual(sorted(batches[2]), ["FEATURE-003", "FEATURE-007"])
        self.assertEqual(batches[3], ["FEATURE-014"])

if __name__ == "__main__":
    unittest.main()
