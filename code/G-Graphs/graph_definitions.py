"""The graph vocabulary from the "Graph Definition" page, as Python functions.

A weighted graph is a dict mapping each vertex to {neighbour: weight}.
For a digraph, graph[u] holds only the edges that leave u.
"""
from __future__ import annotations

from typing import Hashable, Sequence

WeightedGraph = dict[Hashable, dict[Hashable, float]]


def is_adjacent(graph: WeightedGraph, a: Hashable, b: Hashable) -> bool:
    """Is b adjacent to a, i.e. is there a connection from a to b?"""
    return b in graph[a]


def is_path(graph: WeightedGraph, path: Sequence[Hashable]) -> bool:
    """Does an edge exist between every consecutive pair of vertices?"""
    if not path or any(v not in graph for v in path):
        return False
    return all(is_adjacent(graph, a, b) for a, b in zip(path, path[1:]))


def is_simple_path(graph: WeightedGraph, path: Sequence[Hashable]) -> bool:
    """A path in which every vertex is distinct."""
    return is_path(graph, path) and len(set(path)) == len(path)


def path_length(path: Sequence[Hashable]) -> int:
    """Number of edges in the path (one less than the number of vertices)."""
    return len(path) - 1


def path_cost(graph: WeightedGraph, path: Sequence[Hashable]) -> float:
    """Sum of the edge weights along the path."""
    return sum(graph[a][b] for a, b in zip(path, path[1:]))


def is_cycle(graph: WeightedGraph, path: Sequence[Hashable]) -> bool:
    """A path (with at least one edge) that starts and ends at the same vertex."""
    return is_path(graph, path) and len(path) > 1 and path[0] == path[-1]


if __name__ == "__main__":
    # The weighted digraph from the Graph Definition page.
    digraph: WeightedGraph = {
        "A": {"B": 2}, "B": {"E": 4}, "C": {"A": 3}, "D": {"C": 1},
        "E": {"D": 2, "F": 4}, "F": {"E": 3, "G": 1}, "G": {"B": 5},
    }
    assert is_adjacent(digraph, "A", "B")          # A -> B exists
    assert not is_adjacent(digraph, "B", "A")      # but not B -> A

    p = ["A", "B", "E", "D"]
    assert is_path(digraph, p) and is_simple_path(digraph, p)
    assert path_length(p) == 3 and path_cost(digraph, p) == 8
    print(p, "length", path_length(p), "cost", path_cost(digraph, p))

    assert not is_path(digraph, ["A", "C"])        # no edge A -> C
    assert not is_path(digraph, ["A", "Z"])        # Z is not a vertex
    assert not is_path(digraph, [])
    assert is_path(digraph, ["A"]) and path_length(["A"]) == 0

    loop = ["A", "B", "E", "D", "C", "A"]
    assert is_cycle(digraph, loop) and not is_simple_path(digraph, loop)
    assert path_cost(digraph, loop) == 12
    assert is_cycle(digraph, ["E", "F", "E"])
    assert not is_cycle(digraph, ["A"]) and not is_cycle(digraph, p)

    print("graph_definitions.py: all tests passed")
