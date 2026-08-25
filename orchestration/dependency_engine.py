"""
Dependency Engine Module for TourLink Orchestration.
Handles DAG validation, cycle detection, feature readiness checks, and parallel execution calculation.
"""

from typing import List, Dict, Set

class DependencyCycleError(ValueError):
    """Raised when a dependency cycle is detected in the feature graph."""
    pass


class DependencyEngine:
    def __init__(self, feature_nodes: Dict[str, Dict]):
        """
        feature_nodes format:
        {
          "FEATURE-001": {"dependencies": [], "status": "COMPLETE"},
          "FEATURE-002": {"dependencies": ["FEATURE-001"], "status": "PLANNED"},
          ...
        }
        """
        self.nodes = feature_nodes

    def validate_dag(self) -> bool:
        """Verifies that the dependency graph contains no cycles."""
        visited: Set[str] = set()
        rec_stack: Set[str] = set()

        def dfs(node: str):
            visited.add(node)
            rec_stack.add(node)

            deps = self.nodes.get(node, {}).get("dependencies", [])
            for dep in deps:
                if dep not in self.nodes:
                    raise KeyError(f"Dependency '{dep}' referenced by '{node}' does not exist in registry.")
                if dep not in visited:
                    dfs(dep)
                elif dep in rec_stack:
                    raise DependencyCycleError(f"Dependency cycle detected involving '{node}' and '{dep}'")

            rec_stack.remove(node)

        for node_id in self.nodes:
            if node_id not in visited:
                dfs(node_id)
        return True

    def is_feature_ready(self, feature_id: str) -> bool:
        """Returns True if all dependencies of the feature have status 'COMPLETE'."""
        if feature_id not in self.nodes:
            raise KeyError(f"Feature '{feature_id}' not found in registry.")

        deps = self.nodes[feature_id].get("dependencies", [])
        for dep in deps:
            dep_status = self.nodes.get(dep, {}).get("status")
            if dep_status != "COMPLETE":
                return False
        return True

    def get_ready_features(self) -> List[str]:
        """Returns a list of feature IDs whose dependencies are all COMPLETE and are ready for work."""
        ready = []
        for fid, data in self.nodes.items():
            if data.get("status") in ["PLANNED", "SPECIFIED"] and self.is_feature_ready(fid):
                ready.append(fid)
        return ready

    def get_parallel_batches(self) -> List[List[str]]:
        """Returns topological execution levels (batches) of features for parallel execution."""
        self.validate_dag()
        
        in_degree: Dict[str, int] = {fid: 0 for fid in self.nodes}
        graph: Dict[str, List[str]] = {fid: [] for fid in self.nodes}

        for fid, data in self.nodes.items():
            deps = data.get("dependencies", [])
            in_degree[fid] = len(deps)
            for dep in deps:
                if dep in graph:
                    graph[dep].append(fid)
                else:
                    graph[dep] = [fid]

        current_batch = [fid for fid, deg in in_degree.items() if deg == 0]
        batches: List[List[str]] = []

        visited_count = 0
        while current_batch:
            batches.append(sorted(current_batch))
            visited_count += len(current_batch)
            next_batch = []
            for node in current_batch:
                for dependent in graph.get(node, []):
                    in_degree[dependent] -= 1
                    if in_degree[dependent] == 0:
                        next_batch.append(dependent)
            current_batch = next_batch

        if visited_count != len(self.nodes):
            raise DependencyCycleError("Graph contains cycles or disconnected invalid references.")

        return batches
