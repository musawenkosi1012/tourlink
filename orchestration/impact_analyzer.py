"""
Impact Analyzer Module for TourLink Orchestration.
Calculates Change Impact and Blast-Radius across files, APIs, database entities, and downstream features.
"""

from typing import Dict, List, Any

class ImpactAnalyzer:
    @staticmethod
    def calculate_blast_radius(proposed_changes: List[str], dependency_graph: Dict[str, List[str]]) -> Dict[str, Any]:
        """
        Determines direct, indirect, and downstream impacted features.
        """
        direct = set(proposed_changes)
        downstream = set()

        for parent in direct:
            for node, deps in dependency_graph.items():
                if parent in deps:
                    downstream.add(node)

        total_affected = len(direct) + len(downstream)
        if total_affected > 5:
            blast_level = "HIGH"
        elif total_affected > 2:
            blast_level = "MEDIUM"
        else:
            blast_level = "LOW"

        return {
            "direct_impact": sorted(list(direct)),
            "downstream_impact": sorted(list(downstream)),
            "total_affected": total_affected,
            "blast_radius_level": blast_level,
            "recommendation": f"Blast radius is {blast_level}. Require {'broad regression + security testing' if blast_level == 'HIGH' else 'standard test suite'}."
        }
