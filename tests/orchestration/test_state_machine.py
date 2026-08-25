import unittest
from orchestration.state_machine import AgentStateMachine, FeatureStateMachine, InvalidStateTransitionError

class TestStateMachine(unittest.TestCase):
    def test_valid_agent_transitions(self):
        self.assertTrue(AgentStateMachine.validate_transition("PLANNED", "READY"))
        self.assertTrue(AgentStateMachine.validate_transition("READY", "ASSIGNED"))
        self.assertTrue(AgentStateMachine.validate_transition("ASSIGNED", "IN_PROGRESS"))
        self.assertTrue(AgentStateMachine.validate_transition("IN_PROGRESS", "TESTING"))
        self.assertTrue(AgentStateMachine.validate_transition("TESTING", "PASSED"))
        self.assertTrue(AgentStateMachine.validate_transition("PASSED", "COMPLETE"))

    def test_invalid_agent_transitions(self):
        with self.assertRaises(InvalidStateTransitionError):
            AgentStateMachine.validate_transition("PLANNED", "COMPLETE")
        with self.assertRaises(InvalidStateTransitionError):
            AgentStateMachine.validate_transition("IN_PROGRESS", "PASSED")

    def test_valid_feature_transitions(self):
        self.assertTrue(FeatureStateMachine.validate_transition("PLANNED", "SPECIFIED"))
        self.assertTrue(FeatureStateMachine.validate_transition("SPECIFIED", "DEPENDENCIES_VERIFIED"))
        self.assertTrue(FeatureStateMachine.validate_transition("DEPENDENCIES_VERIFIED", "BACKEND_ASSIGNED"))
        self.assertTrue(FeatureStateMachine.validate_transition("BACKEND_ASSIGNED", "FRONTEND_ASSIGNED"))
        self.assertTrue(FeatureStateMachine.validate_transition("FRONTEND_ASSIGNED", "IMPLEMENTATION"))
        self.assertTrue(FeatureStateMachine.validate_transition("IMPLEMENTATION", "FEATURE_TESTING"))
        self.assertTrue(FeatureStateMachine.validate_transition("FEATURE_TESTING", "FEATURE_PASSED"))
        self.assertTrue(FeatureStateMachine.validate_transition("FEATURE_PASSED", "INTEGRATION_TESTING"))
        self.assertTrue(FeatureStateMachine.validate_transition("INTEGRATION_TESTING", "CHROME_QA"))
        self.assertTrue(FeatureStateMachine.validate_transition("CHROME_QA", "SPECIFICATION_VERIFICATION"))
        self.assertTrue(FeatureStateMachine.validate_transition("SPECIFICATION_VERIFICATION", "COMPLETE"))

    def test_invalid_feature_transitions(self):
        with self.assertRaises(InvalidStateTransitionError):
            FeatureStateMachine.validate_transition("PLANNED", "COMPLETE")
        with self.assertRaises(InvalidStateTransitionError):
            FeatureStateMachine.validate_transition("IMPLEMENTATION", "COMPLETE")

if __name__ == "__main__":
    unittest.main()
