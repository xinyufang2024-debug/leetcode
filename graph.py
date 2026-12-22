from __future__ import annotations


class Node:
    def __init__(self, val: int = 0, neighbors: list[Node] | None = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Graph:
    """A graph with node values 1..n, using LeetCode's adjacency format."""

    def __init__(self, adj_list: list[list[int]] | None = None):
        adj_list = adj_list if adj_list is not None else []
        self.nodes = {i: Node(i) for i in range(1, len(adj_list) + 1)}
        self.root = self.nodes.get(1)

        for value, neighbors in enumerate(adj_list, start=1):
            for neighbor in neighbors:
                if neighbor not in self.nodes:
                    raise ValueError(f"Unknown neighbor {neighbor} for node {value}")
                self.nodes[value].neighbors.append(self.nodes[neighbor])

    @staticmethod
    def to_adj_list(node: Node | None) -> list[list[int]]:
        """Serialize nodes reachable from node, ordered by their values.

        Assumes unique, consecutive node values starting at 1, as in
        LeetCode 133. Accepts a cloned node directly, too.
        """
        if node is None:
            return []

        visited = {node}
        stack = [node]
        rows = {}
        while stack:
            current = stack.pop()
            rows[current.val] = [neighbor.val for neighbor in current.neighbors]
            for neighbor in current.neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)

        return [rows[value] for value in sorted(rows)]

    def listGraph(self) -> list[list[int]]:
        return self.to_adj_list(self.root)
