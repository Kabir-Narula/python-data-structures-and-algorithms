"""Breadth-first search, depth-first search and connectivity checks.

Graphs here are plain dictionaries mapping each vertex to a list of its
neighbours (the adjacency list idea, using Python's dict and list):

    graph = {"A": ["B", "C"], "B": ["A", "E", "G"], ...}
"""
from __future__ import annotations

from collections import deque
from typing import Hashable

Graph = dict[Hashable, list[Hashable]]


def bfs(graph: Graph, start: Hashable) -> list[Hashable]:
    """Vertices reachable from start, in breadth-first order.  O(V + E).

    A vertex is marked visited when it is *enqueued*, so it is never put in
    the queue twice.  collections.deque gives O(1) popleft (list.pop(0) is O(n)).
    """
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)
    return order


def dfs_recursive(graph: Graph, start: Hashable) -> list[Hashable]:
    """Vertices reachable from start, in depth-first order.  O(V + E).

    Recursion depth can reach V, and Python's default limit is about 1000
    frames (sys.getrecursionlimit()), so use dfs_iterative for big graphs.
    """
    visited: set[Hashable] = set()
    order: list[Hashable] = []

    def visit(u: Hashable) -> None:
        visited.add(u)
        order.append(u)
        for v in graph[u]:
            if v not in visited:
                visit(v)

    visit(start)
    return order


def dfs_iterative(graph: Graph, start: Hashable) -> list[Hashable]:
    """Same visiting order as dfs_recursive, using an explicit stack."""
    visited: set[Hashable] = set()
    order: list[Hashable] = []
    stack = [start]
    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        # Push in reverse so the first neighbour is popped (visited) first.
        for v in reversed(graph[u]):
            if v not in visited:
                stack.append(v)
    return order


def shortest_path_unweighted(graph: Graph, start: Hashable, goal: Hashable) -> list[Hashable] | None:
    """Path with the fewest edges from start to goal (BFS), or None."""
    previous: dict[Hashable, Hashable | None] = {start: None}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        if u == goal:
            path = []
            while u is not None:
                path.append(u)
                u = previous[u]
            return path[::-1]
        for v in graph[u]:
            if v not in previous:
                previous[v] = u
                queue.append(v)
    return None


def connected_components(graph: Graph) -> list[list[Hashable]]:
    """Connected components of an undirected graph."""
    seen: set[Hashable] = set()
    components = []
    for v in graph:
        if v not in seen:
            component = bfs(graph, v)
            seen.update(component)
            components.append(component)
    return components


def reverse(graph: Graph) -> Graph:
    """The same digraph with every edge direction flipped."""
    rev: Graph = {v: [] for v in graph}
    for u, nbrs in graph.items():
        for v in nbrs:
            rev[v].append(u)
    return rev


def is_strongly_connected(graph: Graph) -> bool:
    """Is there a path from every vertex to every other vertex?

    It is enough to check that some vertex s reaches everything, and that
    everything reaches s (i.e. s reaches everything in the reversed graph).
    """
    if not graph:
        return True
    s = next(iter(graph))
    n = len(graph)
    return len(bfs(graph, s)) == n and len(bfs(reverse(graph), s)) == n


def is_weakly_connected(graph: Graph) -> bool:
    """Ignoring edge directions, is every vertex reachable from every other?"""
    undirected: Graph = {v: list(nbrs) for v, nbrs in graph.items()}
    for u, nbrs in graph.items():
        for v in nbrs:
            undirected[v].append(u)
    return len(connected_components(undirected)) <= 1


if __name__ == "__main__":
    import sys

    # The undirected graph from the Graph Definition page (neighbours in
    # alphabetical order).
    g: Graph = {
        "A": ["B", "C"], "B": ["A", "E", "G"], "C": ["A", "D"],
        "D": ["C", "E"], "E": ["B", "D", "F"], "F": ["E", "G"], "G": ["B", "F"],
    }
    print("BFS from A:", bfs(g, "A"))
    print("DFS from A:", dfs_recursive(g, "A"))
    assert bfs(g, "A") == ["A", "B", "C", "E", "G", "D", "F"]
    assert dfs_recursive(g, "A") == ["A", "B", "E", "D", "C", "F", "G"]
    assert dfs_iterative(g, "A") == dfs_recursive(g, "A")
    assert bfs(g, "G") == ["G", "B", "F", "A", "E", "C", "D"]
    assert dfs_recursive(g, "G") == ["G", "B", "A", "C", "D", "E", "F"]
    for s in g:
        assert dfs_iterative(g, s) == dfs_recursive(g, s)
        assert sorted(bfs(g, s)) == sorted(g)
    assert shortest_path_unweighted(g, "A", "F") in (["A", "B", "E", "F"], ["A", "B", "G", "F"])
    assert shortest_path_unweighted(g, "C", "C") == ["C"]
    assert len(shortest_path_unweighted(g, "D", "G")) == 4
    assert connected_components(g) == [["A", "B", "C", "E", "G", "D", "F"]]

    # Edge cases: isolated vertex, two components, unreachable goal.
    h: Graph = {1: [2], 2: [1], 3: [4], 4: [3], 5: []}
    assert bfs(h, 5) == [5] and dfs_recursive(h, 5) == [5]
    assert connected_components(h) == [[1, 2], [3, 4], [5]]
    assert shortest_path_unweighted(h, 1, 4) is None

    # The digraph from the Representation page is strongly connected...
    dg: Graph = {"A": ["B"], "B": ["E"], "C": ["A"], "D": ["C"],
                 "E": ["D", "F"], "F": ["E", "G"], "G": ["B"]}
    assert is_strongly_connected(dg) and is_weakly_connected(dg)
    # ...but without the edge C -> A nothing can get back to A.
    dg2 = {**dg, "C": []}
    assert not is_strongly_connected(dg2) and is_weakly_connected(dg2)
    assert not is_weakly_connected({"x": ["y"], "y": [], "z": []})
    assert is_strongly_connected({}) and is_weakly_connected({})

    # A long path graph: iterative DFS is fine, recursive DFS hits the limit.
    n = sys.getrecursionlimit() + 100
    path_graph: Graph = {i: [i + 1] for i in range(n)}
    path_graph[n] = []
    assert dfs_iterative(path_graph, 0) == list(range(n + 1))
    try:
        dfs_recursive(path_graph, 0)
        raise AssertionError("expected RecursionError")
    except RecursionError:
        pass

    print("graph_traversal.py: all tests passed")
