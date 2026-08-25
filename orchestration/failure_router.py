"""
Failure Router Module for TourLink Orchestration.
Parses test failures, isolates root cause, generates targeted BUG tasks, and dispatches to Bug-Fix agents.
"""

from typing import Dict, Any

class FailureRouter:
    @staticmethod
    def create_bug_fix_task(feature_id: str, test_stage: str, failure_log: str, affected_component: str) -> Dict[str, Any]:
        """
        Creates a targeted BUG-xxx task based on test failure diagnostic.
        affected_component: 'backend' or 'frontend'
        """
        import uuid
        bug_num = str(uuid.uuid4())[:6].upper()
        bug_id = f"BUG-{bug_num}"

        if affected_component.lower() in ["backend", "be", "api", "database"]:
            assigned_agent = "BUG-FIX-BE"
            task_type = "BUG_FIX_BE"
            allowed_paths = [f"src/backend/**"]
        else:
            assigned_agent = "BUG-FIX-FE"
            task_type = "BUG_FIX_FE"
            allowed_paths = [f"src/frontend/**"]

        return {
            "bug_id": bug_id,
            "feature_id": feature_id,
            "failed_stage": test_stage,
            "assigned_agent": assigned_agent,
            "task_type": task_type,
            "failure_summary": failure_log.split("\n")[0] if failure_log else "Unknown failure",
            "full_failure_trace": failure_log,
            "allowed_file_paths": allowed_paths,
            "retest_pipeline": [
                "FEATURE_TESTING",
                "INTEGRATION_TESTING",
                "CHROME_QA",
                "SPECIFICATION_VERIFICATION"
            ],
            "status": "ASSIGNED"
        }
