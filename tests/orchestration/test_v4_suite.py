import unittest
from orchestration.requirement_tracer import RequirementTracer
from orchestration.agent_trust_engine import AgentTrustEngine
from orchestration.risk_engine import RiskEngine
from orchestration.test_quality_analyzer import TestQualityAnalyzer, AntiGamingViolation
from orchestration.impact_analyzer import ImpactAnalyzer
from orchestration.architecture_guard import ArchitectureGuard, ArchitectureDefectError
from orchestration.ai_security_guard import AISecurityGuard, AISecurityViolation
from orchestration.three_truth_verifier import ThreeTruthVerifier, ThreeTruthVerificationError
from orchestration.self_healing_engine import SelfHealingEngine
from orchestration.decision_engine import DecisionEngine
from orchestration.release_intelligence import ReleaseIntelligence
from orchestration.orchestrator_simulator import OrchestratorSimulator

class TestV4Suite(unittest.TestCase):
    def test_requirement_tracer(self):
        req_graph = [
            {"req_id": "REQ-001", "implementation_status": "COMPLETE", "test_status": "PASSED", "evidence_status": "VERIFIED"},
            {"req_id": "REQ-002", "implementation_status": "PLANNED", "test_status": "PLANNED", "evidence_status": "PENDING"}
        ]
        audit = RequirementTracer.audit_requirements(req_graph)
        self.assertEqual(audit["total_requirements"], 2)
        self.assertIn("REQ-001", audit["fully_verified"])
        self.assertIn("REQ-002", audit["unimplemented"])

    def test_agent_trust_engine(self):
        need = AgentTrustEngine.calculate_agent_need(complexity=3, risk=3, parallelisability=2, dependency_pressure=1, deadline_pressure=1, duplication_risk=0)
        self.assertEqual(need, 10)

        topology = AgentTrustEngine.select_agent_topology("CRITICAL")
        self.assertIn("SECURITY", topology)
        self.assertIn("AUDIT", topology)

        updated_score = AgentTrustEngine.update_trust_score(1.0, 0.1, 0.05)
        self.assertEqual(updated_score, 0.93)

    def test_risk_engine(self):
        dims = {
            "security": "HIGH",
            "financial": "CRITICAL",
            "data": "HIGH",
            "ai": "CRITICAL",
            "privacy": "HIGH",
            "performance": "HIGH",
            "integration": "HIGH",
            "business": "CRITICAL",
            "ux": "MEDIUM",
            "operational": "HIGH"
        }
        evaluated = RiskEngine.evaluate_feature_risk(dims)
        self.assertIn(evaluated["risk_level"], ["HIGH", "CRITICAL"])

    def test_test_quality_analyzer(self):
        good_code = "def test_sum(): assert add(2, 3) == 5"
        res = TestQualityAnalyzer.audit_test_quality(good_code)
        self.assertTrue(res["is_valid"])

        bad_code = "def test_bad(): assert True"
        res_bad = TestQualityAnalyzer.audit_test_quality(bad_code)
        self.assertFalse(res_bad["is_valid"])
        self.assertIn("Trivial weak assertion detected ('assert True').", res_bad["violations"])

    def test_impact_analyzer(self):
        graph = {"F-001": [], "F-002": ["F-001"], "F-003": ["F-001"]}
        impact = ImpactAnalyzer.calculate_blast_radius(["F-001"], graph)
        self.assertIn("F-002", impact["downstream_impact"])
        self.assertIn("F-003", impact["downstream_impact"])

    def test_architecture_guard(self):
        self.assertTrue(ArchitectureGuard.audit_code_architecture("src/backend/service/TripService.java", "public void process() {}"))
        with self.assertRaises(ArchitectureDefectError):
            ArchitectureGuard.audit_code_architecture("src/backend/controller/TripController.java", "jdbcTemplate.update()")

    def test_ai_security_guard(self):
        self.assertTrue(AISecurityGuard.validate_ai_tool_call("searchDestinations", {}, "TOURIST"))
        with self.assertRaises(AISecurityViolation):
            AISecurityGuard.validate_ai_tool_call("unauthorizedTool", {}, "TOURIST")

    def test_three_truth_verifier(self):
        verified = ThreeTruthVerifier.verify_feature_truths(code_truth=True, test_truth=True, runtime_truth=True, spec_truth=True)
        self.assertEqual(verified["verification_status"], "VERIFIED_FEATURE")

        with self.assertRaises(ThreeTruthVerificationError):
            ThreeTruthVerifier.verify_feature_truths(code_truth=True, test_truth=True, runtime_truth=False, spec_truth=True)

    def test_orchestrator_simulations(self):
        s82 = OrchestratorSimulator.run_section_82_simulation()
        self.assertEqual(s82["total_simulated_tasks"], 100)

        s83 = OrchestratorSimulator.run_section_83_adversarial_test()
        self.assertTrue(s83["all_rejected"])

        s84 = OrchestratorSimulator.run_section_84_self_improvement_test()
        self.assertTrue(s84["engineering_memory_updated"])

if __name__ == "__main__":
    unittest.main()
