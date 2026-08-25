import unittest
from orchestration.release_gate_keeper import ReleaseGateKeeper

class TestReleaseGates(unittest.TestCase):
    def test_all_gates_passed(self):
        gate_results = {f"GATE_0{i}": True for i in range(1, 9)}
        result = ReleaseGateKeeper.evaluate_release("REL-MVP-1.0", gate_results)
        self.assertEqual(result["overall_status"], "PASSED")
        self.assertEqual(len(result["blocking_reasons"]), 0)

    def test_failing_gate_rejection(self):
        gate_results = {f"GATE_0{i}": True for i in range(1, 9)}
        gate_results["GATE_07"] = False  # CHR-03 Spec compliance failed
        result = ReleaseGateKeeper.evaluate_release("REL-MVP-1.0", gate_results)
        self.assertEqual(result["overall_status"], "REJECTED")
        self.assertIn("Release Gate GATE_07 failed validation.", result["blocking_reasons"])

if __name__ == "__main__":
    unittest.main()
