"""
State Machine Module for TourLink Orchestration.
Enforces explicit state transitions for Agents and Features.
"""

from typing import Set, Dict

class InvalidStateTransitionError(ValueError):
    """Raised when an invalid state transition is attempted."""
    pass


class AgentStateMachine:
    ALLOWED_TRANSITIONS: Dict[str, Set[str]] = {
        "PLANNED": {"READY", "REJECTED"},
        "READY": {"ASSIGNED", "BLOCKED", "REJECTED"},
        "ASSIGNED": {"IN_PROGRESS", "BLOCKED", "REJECTED"},
        "IN_PROGRESS": {"TESTING", "BLOCKED", "FAILED", "REJECTED"},
        "BLOCKED": {"READY", "IN_PROGRESS", "FAILED", "REJECTED"},
        "TESTING": {"PASSED", "FAILED", "REJECTED"},
        "FAILED": {"FIXING", "REJECTED"},
        "FIXING": {"TESTING", "FAILED", "REJECTED"},
        "PASSED": {"COMPLETE", "REJECTED"},
        "COMPLETE": set(),
        "REJECTED": set()
    }

    @classmethod
    def validate_transition(cls, current_state: str, next_state: str) -> bool:
        if current_state not in cls.ALLOWED_TRANSITIONS:
            raise InvalidStateTransitionError(f"Unknown current agent state: {current_state}")
        
        allowed = cls.ALLOWED_TRANSITIONS[current_state]
        if next_state not in allowed:
            raise InvalidStateTransitionError(
                f"Invalid Agent transition from '{current_state}' to '{next_state}'. Allowed: {sorted(list(allowed))}"
            )
        return True


class FeatureStateMachine:
    ALLOWED_TRANSITIONS: Dict[str, Set[str]] = {
        "PLANNED": {"SPECIFIED", "FAILED"},
        "SPECIFIED": {"DEPENDENCIES_VERIFIED", "FAILED"},
        "DEPENDENCIES_VERIFIED": {"BACKEND_ASSIGNED", "FAILED"},
        "BACKEND_ASSIGNED": {"FRONTEND_ASSIGNED", "FAILED"},
        "FRONTEND_ASSIGNED": {"IMPLEMENTATION", "FAILED"},
        "IMPLEMENTATION": {"FEATURE_TESTING", "FAILED"},
        "FEATURE_TESTING": {"FEATURE_PASSED", "FAILED"},
        "FEATURE_PASSED": {"INTEGRATION_TESTING", "FAILED"},
        "INTEGRATION_TESTING": {"CHROME_QA", "FAILED"},
        "CHROME_QA": {"SPECIFICATION_VERIFICATION", "FAILED"},
        "SPECIFICATION_VERIFICATION": {"COMPLETE", "FAILED"},
        "FAILED": {"FIXING"},
        "FIXING": {"FEATURE_TESTING", "INTEGRATION_TESTING", "CHROME_QA", "SPECIFICATION_VERIFICATION", "FAILED"},
        "COMPLETE": set()
    }

    @classmethod
    def validate_transition(cls, current_state: str, next_state: str) -> bool:
        if current_state not in cls.ALLOWED_TRANSITIONS:
            raise InvalidStateTransitionError(f"Unknown current feature state: {current_state}")
        
        allowed = cls.ALLOWED_TRANSITIONS[current_state]
        if next_state not in allowed:
            raise InvalidStateTransitionError(
                f"Invalid Feature transition from '{current_state}' to '{next_state}'. Allowed: {sorted(list(allowed))}"
            )
        return True
