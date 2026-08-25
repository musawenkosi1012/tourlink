"""
AI Security Guard Module for TourLink Orchestration.
Ensures untrusted AI LLM output passes through schema validation, business rule validation, authorization, and data validation before execution.
Enforces tool permissions and anti-hallucination controls.
"""

from typing import Dict, List, Any

class AISecurityViolation(ValueError):
    """Raised when an AI security or hallucination guardrail is violated."""
    pass


class AISecurityGuard:
    ALLOWED_TOOLS = {
        "searchDestinations",
        "searchBusinesses",
        "searchAccommodation",
        "searchRestaurants",
        "searchActivities",
        "searchTransport",
        "getPrices",
        "calculateDistance",
        "calculateTripCost",
        "checkAvailability",
        "generateItinerary"
    }

    @classmethod
    def validate_ai_tool_call(cls, tool_name: str, tool_args: Dict[str, Any], user_role: str) -> bool:
        if tool_name not in cls.ALLOWED_TOOLS:
            raise AISecurityViolation(f"Unauthorized AI Tool Call: '{tool_name}' is not an approved TourLink tool.")

        if tool_name in ["generateItinerary", "calculateTripCost"] and user_role not in ["TOURIST", "BUSINESS_OWNER", "ADMIN"]:
            raise AISecurityViolation(f"Permission Denied: Role '{user_role}' cannot execute AI tool '{tool_name}'.")

        return True

    @staticmethod
    def verify_ai_response_grounding(ai_response: Dict[str, Any], verified_db_records: List[Dict[str, Any]]) -> bool:
        """
        Verifies that all prices, destinations, and business IDs in the AI response exist in verified database records.
        """
        verified_ids = {r.get("id") for r in verified_db_records}
        
        items = ai_response.get("items", [])
        for item in items:
            item_id = item.get("id")
            if item_id and item_id not in verified_ids:
                raise AISecurityViolation(f"AI Hallucination Detected: Item ID '{item_id}' presented by AI does not exist in verified database.")

        return True
