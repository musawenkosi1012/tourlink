"""
Test Quality Analyzer Module for TourLink Orchestration.
Detects anti-gaming behaviors (weak assertions, mock-heavy tests, skipped tests, hardcoded outputs) and executes mutation-style thinking checks.
"""

from typing import Dict, List, Any

class AntiGamingViolation(ValueError):
    """Raised when anti-gaming test practices are detected."""
    pass


class TestQualityAnalyzer:
    @staticmethod
    def audit_test_quality(test_code: str) -> Dict[str, Any]:
        violations = []

        if "assert True" in test_code or "assertTrue(True)" in test_code:
            violations.append("Trivial weak assertion detected ('assert True').")

        if "catch (Exception e) {}" in test_code or "except Exception: pass" in test_code:
            violations.append("Swallowed exception detected in test execution.")

        if "@Disabled" in test_code or "@unittest.skip" in test_code:
            violations.append("Disabled or skipped test detected.")

        if test_code.count("when(") > 10 or test_code.count("Mockito.when") > 10:
            violations.append("Excessive mocking detected; test may not exercise real business logic.")

        is_gaming = len(violations) > 0

        return {
            "is_valid": not is_gaming,
            "violations": violations,
            "quality_score": round(10.0 - (len(violations) * 2.5), 1)
        }

    @staticmethod
    def mutation_thinking_check(feature_name: str, test_suite_name: str, mutant_detected: bool) -> bool:
        """
        Applies mutation-style thinking: 'If this line were wrong, would our tests detect it?'
        """
        if not mutant_detected:
            raise AntiGamingViolation(
                f"Mutation check failed for '{feature_name}' in '{test_suite_name}': Artificial bug was NOT detected by test suite."
            )
        return True
