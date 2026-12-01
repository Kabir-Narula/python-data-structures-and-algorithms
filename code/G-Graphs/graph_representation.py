"""Adjacency matrix and adjacency list representations of a graph.

Vertices are numbered 0 .. n-1, exactly like the A-0, B-1, ... G-6 labels
used in the notes.  Both classes support directed or undirected graphs,
with or without weights (an unweighted edge simply has weight 1).
"""
from __future__ import annotations

from typing import Iterator

Edge = tuple[int, int, float]       # (from, to, weight)


class AdjacencyMatrix:
    """Graph stored as an n x n list of lists.

    matrix[u][v] is the weight of the edge u -> v, or 0 if there is no edge
    (so, as in the notes, an edge weight of 0 cannot be stored).

    Memory: Theta(V^2).  has_edge / weight: O(1).  neighbours(u): O(V).
    """

    def __init__(self, num_vertices: int, directed: bool = True) -> None:
        self.directed = directed
        self.matrix: list[list[float]] = [[0] * num_vertices for _ in range(num_vertices)]
        # Note: [[0] * n] * n would make n references to the SAME row.

    @property
    def num_vertices(self) -> int:
        return len(self.matrix)

    def add_edge(self, u: int, v: int, weight: float = 1) -> None:
        if weight == 0:
            raise ValueError("0 means 'no edge' in this representation")
        self.matrix[u][v] = weight
        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u: int, v: int) -> None:
        self.matrix[u][v] = 0
        if not self.directed:
            self.matrix[v][u] = 0

    def has_edge(self, u: int, v: int) -> bool:
        return self.matrix[u][v] != 0

    def weight(self, u: int, v: int) -> float:
        return self.matrix[u][v]

    def neighbours(self, u: int) -> Iterator[tuple[int, float]]:
        """Vertices directly reachable from u, with edge weights.  O(V)."""
        for v, w in enumerate(self.matrix[u]):
            if w != 0:
                yield v, w

    def edges(self) -> list[Edge]:
        result = []
        for u in range(self.num_vertices):
            for v, w in self.neighbours(u):
                if self.directed or u <= v:
                    result.append((u, v, w))
        return result


class AdjacencyList:
    """Graph stored as a list of neighbour lists.

    adj[u] is a Python list of (v, weight) pairs, one per edge u -> v.  The
    notes draw these as linked lists; a Python list plays the same role
    (append is amortized O(1) and iteration is in insertion order).

    Memory: Theta(V + E).  has_edge: O(degree(u)).  neighbours(u): O(degree(u)).
    """

    def __init__(self, num_vertices: int, directed: bool = True) -> None:
        self.directed = directed
        self.adj: list[list[tuple[int, float]]] = [[] for _ in range(num_vertices)]

    @property
    def num_vertices(self) -> int:
        return len(self.adj)

    def add_edge(self, u: int, v: int, weight: float = 1) -> None:
        self.adj[u].append((v, weight))
        if not self.directed and u != v:
            self.adj[v].append((u, weight))

    def remove_edge(self, u: int, v: int) -> None:
        self.adj[u] = [(x, w) for x, w in self.adj[u] if x != v]
        if not self.directed:
            self.adj[v] = [(x, w) for x, w in self.adj[v] if x != u]

    def has_edge(self, u: int, v: int) -> bool:
        return any(x == v for x, _ in self.adj[u])

    def weight(self, u: int, v: int) -> float:
        for x, w in self.adj[u]:
            if x == v:
                return w
        return 0

    def neighbours(self, u: int) -> Iterator[tuple[int, float]]:
        return iter(self.adj[u])

    def edges(self) -> list[Edge]:
        result = []
        for u in range(self.num_vertices):
            for v, w in self.adj[u]:
                if self.directed or u <= v:
                    result.append((u, v, w))
        return result


LABELS = "ABCDEFG"
INDEX = {label: i for i, label in enumerate(LABELS)}


def build(cls: type, edges: list[tuple[str, str, float]], directed: bool) -> AdjacencyMatrix | AdjacencyList:
    """Build a graph on vertices A-G from (from_label, to_label, weight) triples."""
    g = cls(len(LABELS), directed)
    for u, v, w in edges:
        g.add_edge(INDEX[u], INDEX[v], w)
    return g


if __name__ == "__main__":
    # The weighted digraph used on the Representation page.
    digraph_edges = [("A", "B", 2), ("B", "E", 4), ("C", "A", 3), ("D", "C", 1),
                     ("E", "D", 2), ("E", "F", 4), ("F", "E", 3), ("F", "G", 1),
                     ("G", "B", 5)]
    m = build(AdjacencyMatrix, digraph_edges, directed=True)
    assert m.matrix == [
        [0, 2, 0, 0, 0, 0, 0],   # A-0
        [0, 0, 0, 0, 4, 0, 0],   # B-1
        [3, 0, 0, 0, 0, 0, 0],   # C-2
        [0, 0, 1, 0, 0, 0, 0],   # D-3
        [0, 0, 0, 2, 0, 4, 0],   # E-4
        [0, 0, 0, 0, 3, 0, 1],   # F-5
        [0, 5, 0, 0, 0, 0, 0],   # G-6
    ]
    assert m.has_edge(INDEX["A"], INDEX["B"]) and not m.has_edge(INDEX["B"], INDEX["A"])
    assert m.weight(INDEX["F"], INDEX["G"]) == 1

    lst = build(AdjacencyList, digraph_edges, directed=True)
    printable = {LABELS[u]: [(LABELS[v], w) for v, w in lst.neighbours(u)] for u in range(7)}
    assert printable == {"A": [("B", 2)], "B": [("E", 4)], "C": [("A", 3)],
                         "D": [("C", 1)], "E": [("D", 2), ("F", 4)],
                         "F": [("E", 3), ("G", 1)], "G": [("B", 5)]}
    for label, nbrs in printable.items():
        print(label, "->", " -> ".join(f"{v}({w})" for v, w in nbrs))

    # Both representations describe the same graph.
    assert sorted(m.edges()) == sorted(lst.edges()) and len(m.edges()) == 9
    for u in range(7):
        for v in range(7):
            assert m.has_edge(u, v) == lst.has_edge(u, v)
            assert m.weight(u, v) == lst.weight(u, v)

    # "A graph with no weights or directions" example.
    undirected = [("A", "B", 1), ("A", "C", 1), ("B", "E", 1), ("B", "G", 1),
                  ("C", "D", 1), ("D", "E", 1), ("E", "F", 1), ("F", "G", 1)]
    um = build(AdjacencyMatrix, undirected, directed=False)
    assert um.matrix == [
        [0, 1, 1, 0, 0, 0, 0],
        [1, 0, 0, 0, 1, 0, 1],
        [1, 0, 0, 1, 0, 0, 0],
        [0, 0, 1, 0, 1, 0, 0],
        [0, 1, 0, 1, 0, 1, 0],
        [0, 0, 0, 0, 1, 0, 1],
        [0, 1, 0, 0, 0, 1, 0],
    ]
    assert all(um.matrix[i][j] == um.matrix[j][i] for i in range(7) for j in range(7))
    ul = build(AdjacencyList, undirected, directed=False)
    assert sorted(LABELS[v] for v, _ in ul.neighbours(INDEX["E"])) == ["B", "D", "F"]
    assert len(ul.edges()) == len(um.edges()) == 8

    # "A graph with weights and directions" example (note the self-loop B -> B).
    weighted = [("A", "B", 2), ("A", "D", 4), ("B", "B", 3), ("C", "A", 3),
                ("D", "C", 2), ("E", "D", 2), ("E", "B", 4), ("E", "F", 4),
                ("F", "E", 3), ("F", "G", 1), ("G", "B", 5)]
    wm = build(AdjacencyMatrix, weighted, directed=True)
    assert wm.matrix[INDEX["B"]] == [0, 3, 0, 0, 0, 0, 0]
    assert wm.matrix[INDEX["E"]] == [0, 4, 0, 2, 0, 4, 0]

    # remove_edge, and the shared-row pitfall the comment warns about.
    lst.remove_edge(INDEX["E"], INDEX["D"])
    m.remove_edge(INDEX["E"], INDEX["D"])
    assert not lst.has_edge(INDEX["E"], INDEX["D"]) and not m.has_edge(INDEX["E"], INDEX["D"])
    assert sorted(m.edges()) == sorted(lst.edges())
    ul.remove_edge(INDEX["A"], INDEX["B"])
    assert not ul.has_edge(INDEX["B"], INDEX["A"])
    shared = [[0] * 3] * 3
    shared[0][1] = 5
    assert shared[2][1] == 5                     # every "row" changed!
    try:
        m.add_edge(0, 1, 0)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
    assert AdjacencyMatrix(0).edges() == [] and AdjacencyList(0).edges() == []

    print("graph_representation.py: all tests passed")
