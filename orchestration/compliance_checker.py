"""
Compliance Checker Module for TourLink Orchestration.
Executes Specification Compliance QA (CHR-03 logic).
"""

from typing import Dict, List, Any

class ComplianceChecker:
    @staticmethod
    def evaluate_compliance(spec_requirements: List[str], actual_features: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Compares specified requirements against actual implemented features.
        actual_features format: [{"name": "Auth", "status": "IMPLEMENTED", "matches_spec": True}]
        """
        implemented = []
        partially_implemented = []
        missing = []
        incorrect = []
        unauthorized_extra = []

        actual_names = {f["name"] for f in actual_features}

        for req in spec_requirements:
            match = next((f for f in actual_features if f["name"] == req), None)
            if not match:
                missing.append(req)
            elif match.get("status") == "PARTIAL":
                partially_implemented.append(req)
            elif match.get("matches_spec") is False:
                incorrect.append(req)
            else:
                implemented.append(req)

        for feat in actual_features:
            if feat["name"] not in spec_requirements:
                unauthorized_extra.append(feat["name"])

        is_compliant = (len(missing) == 0 and len(partially_implemented) == 0 and len(incorrect) == 0 and len(unauthorized_extra) == 0)

        return {
            "is_compliant": is_compliant,
            "implemented_count": len(implemented),
            "missing_requirements": missing,
            "partially_implemented": partially_implemented,
            "incorrect_behavior": incorrect,
            "unauthorized_extra": unauthorized_extra,
            "compliance_percentage": (len(implemented) / len(spec_requirements) * 100.0) if spec_requirements else 100.0
        }
