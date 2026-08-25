"""
Agent Trust Engine Module for TourLink Orchestration.
Calculates Agent Trust Scores, Topology Selection, and Capability Matching.
"""

from typing import Dict, List, Any

class AgentTrustEngine:
    @staticmethod
    def calculate_agent_need(complexity: int, risk: int, parallelisability: int, dependency_pressure: int, deadline_pressure: int, duplication_risk: int) -> int:
        """
        Formula: AGENT_NEED = complexity + risk + parallelisability + dependency_pressure + deadline_pressure - duplication_risk
        """
        need = complexity + risk + parallelisability + dependency_pressure + deadline_pressure - duplication_risk
        return max(1, min(need, 10))

    @staticmethod
    def select_agent_topology(risk_level: str) -> List[str]:
        """
        Returns agent topology based on feature risk level per Section 6 rules.
        """
        if risk_level == "LOW":
            return ["BACKEND", "FRONTEND", "QA"]
        elif risk_level == "MEDIUM":
            return ["BACKEND", "FRONTEND", "QA", "SECURITY", "PERFORMANCE"]
        elif risk_level == "HIGH":
            return ["BACKEND", "BACKEND", "FRONTEND", "FRONTEND", "QA", "SECURITY", "PERFORMANCE", "DATABASE", "ALGORITHM", "INTEGRATION", "BROWSER"]
        elif risk_level == "CRITICAL":
            return ["ARCH", "SECURITY", "PERFORMANCE", "QA", "AUDIT", "BROWSER"]
        return ["BACKEND", "FRONTEND", "QA"]

    @staticmethod
    def update_trust_score(current_score: float, defect_rate: float, review_rejection_rate: float) -> float:
        """
        Updates trust score based on evidence of past task performance.
        """
        penalty = (defect_rate * 0.4) + (review_rejection_rate * 0.6)
        new_score = max(0.1, min(1.0, current_score - penalty))
        return round(new_score, 2)
