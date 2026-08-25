"""
Risk Engine Module for TourLink Orchestration.
Evaluates 10 risk dimensions to determine feature risk level and required testing depth.
"""

from typing import Dict, Any

class RiskEngine:
    DIMENSION_WEIGHTS = {
        "security": 2.0,
        "financial": 2.0,
        "data": 1.5,
        "ai": 1.5,
        "privacy": 1.2,
        "performance": 1.0,
        "integration": 1.0,
        "business": 1.0,
        "ux": 0.8,
        "operational": 0.8
    }

    LEVEL_MAP = {"LOW": 1.0, "MEDIUM": 2.0, "HIGH": 3.0, "CRITICAL": 4.0}

    @classmethod
    def evaluate_feature_risk(cls, dimensions: Dict[str, str]) -> Dict[str, Any]:
        total_score = 0.0
        max_possible = sum(cls.DIMENSION_WEIGHTS.values()) * 4.0

        for dim, weight in cls.DIMENSION_WEIGHTS.items():
            level_str = dimensions.get(dim, "LOW").upper()
            val = cls.LEVEL_MAP.get(level_str, 1.0)
            total_score += val * weight

        normalized = round((total_score / max_possible) * 10.0, 1)

        if normalized >= 8.0:
            risk_level = "CRITICAL"
        elif normalized >= 6.0:
            risk_level = "HIGH"
        elif normalized >= 4.0:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        return {
            "risk_score": normalized,
            "risk_level": risk_level,
            "dimensions": dimensions,
            "required_testing_depth": cls.get_testing_depth(risk_level)
        }

    @staticmethod
    def get_testing_depth(risk_level: str) -> str:
        if risk_level == "LOW":
            return "NORMAL_TESTING"
        elif risk_level == "MEDIUM":
            return "ADDITIONAL_INTEGRATION_TESTING"
        elif risk_level == "HIGH":
            return "SECURITY_PERFORMANCE_INTEGRATION_BROWSER"
        else:
            return "CRITICAL_INDEPENDENT_AUDIT_SECURITY_PERFORMANCE_BROWSER"
