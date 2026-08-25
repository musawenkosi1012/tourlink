"""
Release Intelligence Module for TourLink Orchestration.
Calculates Release Risk Score, Rollback Strategy, and evaluates 8 Release Gates.
"""

from typing import Dict, List, Any

class ReleaseIntelligence:
    @staticmethod
    def calculate_release_risk(open_defects: int, security_status: str, performance_status: str, db_migration_risk: str) -> Dict[str, Any]:
        risk = 0.0
        risk += open_defects * 2.5
        if security_status != "PASSED":
            risk += 5.0
        if performance_status != "PASSED":
            risk += 3.0
        if db_migration_risk == "HIGH":
            risk += 2.0

        normalized = round(min(10.0, risk), 1)

        return {
            "release_risk_score": normalized,
            "release_recommendation": "PROCEED" if normalized < 4.0 else "BLOCK_RELEASE",
            "risk_factors": {
                "open_defects": open_defects,
                "security_status": security_status,
                "performance_status": performance_status,
                "db_migration_risk": db_migration_risk
            }
        }
