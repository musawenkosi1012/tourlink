"""
Self Healing Engine Module for TourLink Orchestration.
Handles task failures, classifies errors, updates engineering memory, updates trust scores, and prevents infinite retries.
"""

from typing import Dict, Any, List

class SelfHealingEngine:
    @staticmethod
    def handle_agent_failure(agent_id: str, task_id: str, failure_type: str, retry_count: int, failure_pattern_db: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Processes an agent failure event per Section 35 & 36 rules.
        """
        # Preserve evidence & classify failure
        is_task_specific = failure_type in ["BAD_SPEC", "ENV_TIMEOUT"]
        is_agent_specific = failure_type in ["SYNTAX_ERROR", "BOUNDARY_VIOLATION", "ANTI_GAMING_FAIL"]

        should_retry = retry_count < 2 and is_task_specific

        action = "RETRY_TASK" if should_retry else "REASSIGN_AGENT"

        # Check for recurring failure pattern (Section 84 Self-Improvement)
        matching_pattern = next((p for p in failure_pattern_db if p.get("trigger") == failure_type), None)
        if matching_pattern:
            matching_pattern["occurrences"] = matching_pattern.get("occurrences", 0) + 1
            recommendation = f"Recurring pattern '{matching_pattern['pattern_id']}' detected ({matching_pattern['occurrences']} times). Response action: {matching_pattern['response_action']}"
        else:
            recommendation = "New failure pattern recorded. Assign reviewer for next attempt."

        return {
            "agent_id": agent_id,
            "task_id": task_id,
            "failure_type": failure_type,
            "action": action,
            "should_retry": should_retry,
            "trust_score_penalty": 0.15 if is_agent_specific else 0.0,
            "recommendation": recommendation
        }
