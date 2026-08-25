import unittest
from orchestration.failure_router import FailureRouter

class TestFailureRouter(unittest.TestCase):
    def test_backend_failure_routing(self):
        bug_task = FailureRouter.create_bug_fix_task(
            feature_id="FEATURE-029",
            test_stage="FEATURE_TESTING",
            failure_log="NullPointerException in TripPlannerService.java:45",
            affected_component="backend"
        )
        self.assertTrue(bug_task["bug_id"].startswith("BUG-"))
        self.assertEqual(bug_task["assigned_agent"], "BUG-FIX-BE")
        self.assertEqual(bug_task["task_type"], "BUG_FIX_BE")
        self.assertIn("src/backend/**", bug_task["allowed_file_paths"])

    def test_frontend_failure_routing(self):
        bug_task = FailureRouter.create_bug_fix_task(
            feature_id="FEATURE-029",
            test_stage="CHROME_QA",
            failure_log="Element #transport-selector not found",
            affected_component="frontend"
        )
        self.assertEqual(bug_task["assigned_agent"], "BUG-FIX-FE")
        self.assertEqual(bug_task["task_type"], "BUG_FIX_FE")
        self.assertIn("src/frontend/**", bug_task["allowed_file_paths"])

if __name__ == "__main__":
    unittest.main()
