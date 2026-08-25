import unittest
from orchestration.compliance_checker import ComplianceChecker

class TestComplianceChecker(unittest.TestCase):
    def setUp(self):
        self.spec_reqs = ["Auth", "Destinations", "AI_Planner", "PostGIS"]

    def test_full_compliance(self):
        actual = [
            {"name": "Auth", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "Destinations", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "AI_Planner", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "PostGIS", "status": "IMPLEMENTED", "matches_spec": True}
        ]
        res = ComplianceChecker.evaluate_compliance(self.spec_reqs, actual)
        self.assertTrue(res["is_compliant"])
        self.assertEqual(res["compliance_percentage"], 100.0)

    def test_non_compliance_missing_feature(self):
        actual = [
            {"name": "Auth", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "Destinations", "status": "IMPLEMENTED", "matches_spec": True}
        ]
        res = ComplianceChecker.evaluate_compliance(self.spec_reqs, actual)
        self.assertFalse(res["is_compliant"])
        self.assertIn("AI_Planner", res["missing_requirements"])
        self.assertIn("PostGIS", res["missing_requirements"])

    def test_unauthorized_extra_feature(self):
        actual = [
            {"name": "Auth", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "Destinations", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "AI_Planner", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "PostGIS", "status": "IMPLEMENTED", "matches_spec": True},
            {"name": "UnauthorizedCryptoPayment", "status": "IMPLEMENTED", "matches_spec": True}
        ]
        res = ComplianceChecker.evaluate_compliance(self.spec_reqs, actual)
        self.assertFalse(res["is_compliant"])
        self.assertIn("UnauthorizedCryptoPayment", res["unauthorized_extra"])

if __name__ == "__main__":
    unittest.main()
