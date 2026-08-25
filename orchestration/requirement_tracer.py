"""
Requirement Tracer Module for TourLink Orchestration.
Manages Requirement Graph traceability: REQ -> FEATURE -> USER STORY -> ACCEPTANCE CRITERIA -> IMPLEMENTATION -> TEST -> EVIDENCE.
"""

from typing import Dict, List, Any

class RequirementTracer:
    @staticmethod
    def audit_requirements(req_graph: List[Dict[str, Any]]) -> Dict[str, Any]:
        unimplemented = []
        partially_implemented = []
        implemented_untested = []
        tested_unverified = []
        fully_verified = []

        for req in req_graph:
            req_id = req.get("req_id")
            impl_status = req.get("implementation_status", "PLANNED")
            test_status = req.get("test_status", "PLANNED")
            evid_status = req.get("evidence_status", "PENDING")

            if impl_status == "PLANNED":
                unimplemented.append(req_id)
            elif impl_status == "PARTIAL":
                partially_implemented.append(req_id)
            elif impl_status == "COMPLETE" and test_status != "PASSED":
                implemented_untested.append(req_id)
            elif test_status == "PASSED" and evid_status != "VERIFIED":
                tested_unverified.append(req_id)
            elif impl_status == "COMPLETE" and test_status == "PASSED" and evid_status == "VERIFIED":
                fully_verified.append(req_id)

        return {
            "total_requirements": len(req_graph),
            "unimplemented": unimplemented,
            "partially_implemented": partially_implemented,
            "implemented_untested": implemented_untested,
            "tested_unverified": tested_unverified,
            "fully_verified": fully_verified,
            "coverage_percentage": (len(fully_verified) / len(req_graph) * 100.0) if req_graph else 0.0
        }
