"""
Decision Engine Module for TourLink Orchestration.
Evaluates multi-option technical choices against constraints, risk, cost, complexity, performance, and security.
Resolves agent conflicts per Section 38 & 55 rules.
"""

from typing import Dict, List, Any

class DecisionEngine:
    @staticmethod
    def evaluate_options(decision_id: str, title: str, options: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        options format: [
          {"name": "Option A", "complexity": "LOW", "risk": "LOW", "cost": "LOW", "security": "HIGH", "score": 9.0}, ...
        ]
        """
        best_option = max(options, key=lambda opt: opt.get("score", 0))

        return {
            "decision_id": decision_id,
            "title": title,
            "selected_option": best_option["name"],
            "rationale": f"Selected '{best_option['name']}' based on highest weighted evaluation score ({best_option['score']}).",
            "evaluations": options
        }

    @staticmethod
    def resolve_conflict(topic: str, claims: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Resolves conflicts between agents by routing to authoritative domain role.
        """
        if "security" in topic.lower():
            authority = "SECURITY"
        elif "architecture" in topic.lower():
            authority = "ARCH"
        elif "product" in topic.lower():
            authority = "PROD"
        elif "performance" in topic.lower():
            authority = "PERFORMANCE"
        elif "data" in topic.lower():
            authority = "DATABASE"
        elif "ai" in topic.lower():
            authority = "AI"
        else:
            authority = "ORCH"

        return {
            "topic": topic,
            "authoritative_domain": authority,
            "resolution": f"Escalated to '{authority}' authority for evidence-based resolution."
        }
