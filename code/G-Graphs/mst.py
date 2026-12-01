"""Minimum spanning trees: Kruskal's algorithm (with a disjoint set) and
Prim's algorithm (with a min-heap).

Graphs are undirected and weighted.  Kruskal's works on an edge list;
Prim's works on a dict mapping vertex -> {neighbour: weight}.
"""
from __future__ import annotations

import heapq
from typing import Hashable

Edge = tuple[Hashable, Hashable, float]                # (u, v, weight)
WeightedGraph = dict[Hashable, dict[Hashable, float]]


class DisjointSet:
    """Union-find with union by rank and path compression.

    find and union run in O(alpha(n)) amortized time, where alpha is the
    inverse Ackermann function (at most 4 for any realistic n).
    """

    def __init__(self) -> None:
        self.parent: dict[Hashable, Hashable] = {}
        self.rank: dict[Hashable, int] = {}

    def make_set(self, x: Hashable) -> None:
        self.parent[x] = x
        self.rank[x] = 0

    def find_set(self, x: Hashable) -> Hashable:
        """Return the representative of x's set (compressing the path)."""
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:               # point everything at root
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: Hashable, b: Hashable) -> bool:
        """Merge the sets containing a and b. Return False if already joined."""
        ra, rb = self.find_set(a), self.find_set(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:           # attach shorter tree
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

    def sets(self) -> list[set[Hashable]]:
        groups: dict[Hashable, set[Hashable]] = {}
        for x in self.parent:
            groups.setdefault(self.find_set(x), set()).add(x)
        return list(groups.values())


def kruskal(vertices: list[Hashable], edges: list[Edge]) -> tuple[list[Edge], float, list[str]]:
    """Kruskal's MST.  O(E log E) for the sort; union-find is almost O(1).

    Returns (mst_edges, total_weight, log) where log describes every edge
    considered.  On a disconnected graph the result is a spanning forest.
    """
    ds = DisjointSet()
    for v in vertices:
        ds.make_set(v)

    mst: list[Edge] = []
    log = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):   # sort edges by weight
        ep1, ep2 = ds.find_set(u), ds.find_set(v)
        if ep1 != ep2:                                  # different sets
            ds.union(ep1, ep2)
            mst.append((u, v, w))
            log.append(f"add ({u},{v}) w={w}")
        else:
            log.append(f"skip ({u},{v}) w={w}: same set")
        if len(mst) == len(vertices) - 1:
            break                                       # tree is complete
    return mst, sum(w for _, _, w in mst), log


def prim(graph: WeightedGraph, root: Hashable) -> tuple[list[Edge], float]:
    """Prim's MST grown from root, using heapq.  O(E log V).

    The heap holds (weight, vertex, parent) entries: "vertex can join the
    tree through an edge of this weight to parent".  heapq has no
    decrease-key, so a cheaper edge is pushed as a new entry and outdated
    entries are skipped when popped.  Only root's component is spanned.
    """
    in_tree: set[Hashable] = set()
    mst: list[Edge] = []
    heap: list[tuple[float, int, Hashable, Hashable | None]] = [(0, 0, root, None)]
    best = {root: 0}           # cheapest known edge weight to join the tree
    counter = 1                # tie-breaker so vertices are never compared

    while heap:
        w, _, v, parent = heapq.heappop(heap)
        if v in in_tree:
            continue                                    # stale entry
        in_tree.add(v)
        if parent is not None:
            mst.append((parent, v, w))
        for nbr, nw in graph[v].items():
            if nbr not in in_tree and nw < best.get(nbr, float("inf")):
                best[nbr] = nw                          # update weight, parent
                heapq.heappush(heap, (nw, counter, nbr, v))
                counter += 1
    return mst, sum(w for _, _, w in mst)


def to_adjacency(edges: list[Edge]) -> WeightedGraph:
    graph: WeightedGraph = {}
    for u, v, w in edges:
        graph.setdefault(u, {})[v] = w
        graph.setdefault(v, {})[u] = w
    return graph


if __name__ == "__main__":
    import itertools
    import random

    # The example graph from the notes.
    vertices = list("ABCDEFG")
    edges = [("A", "B", 2), ("A", "C", 3), ("B", "E", 4), ("B", "G", 5),
             ("C", "D", 1), ("D", "E", 2), ("E", "F", 4), ("F", "G", 1)]

    # Kruskal: Python's sort is stable, so equal weights keep this order.
    order = [(u, v) for u, v, _ in sorted(edges, key=lambda e: (e[2], e[0], e[1]))]
    assert order == [("C", "D"), ("F", "G"), ("A", "B"), ("D", "E"),
                     ("A", "C"), ("B", "E"), ("E", "F"), ("B", "G")]
    mst, total, log = kruskal(vertices, edges)
    print("\n".join(log))
    assert [(u, v) for u, v, _ in mst] == [("C", "D"), ("F", "G"), ("A", "B"),
                                          ("D", "E"), ("A", "C"), ("E", "F")]
    assert log[5] == "skip (B,E) w=4: same set" and total == 13

    # Disjoint sets after each step match the table in the notes.
    ds = DisjointSet()
    for v in vertices:
        ds.make_set(v)
    expected_sets = [
        [{"A"}, {"B"}, {"C", "D"}, {"E"}, {"F"}, {"G"}],
        [{"A"}, {"B"}, {"C", "D"}, {"E"}, {"F", "G"}],
        [{"A", "B"}, {"C", "D"}, {"E"}, {"F", "G"}],
        [{"A", "B"}, {"C", "D", "E"}, {"F", "G"}],
        [{"A", "B", "C", "D", "E"}, {"F", "G"}],
        [{"A", "B", "C", "D", "E"}, {"F", "G"}],          # (B,E) rejected
        [{"A", "B", "C", "D", "E", "F", "G"}],            # (E,F) added
    ]
    for (u, v), want in zip(order, expected_sets):
        ds.union(u, v)
        assert sorted(map(sorted, ds.sets())) == sorted(map(sorted, want))
    assert not ds.union("B", "G")                         # already joined

    # Prim from A adds vertices in the order B, C, D, E, F, G.
    graph = to_adjacency(edges)
    pmst, ptotal = prim(graph, "A")
    print("Prim:", pmst, "total", ptotal)
    assert pmst == [("A", "B", 2), ("A", "C", 3), ("C", "D", 1),
                    ("D", "E", 2), ("E", "F", 4), ("F", "G", 1)]
    assert ptotal == 13

    # Practice question answers.
    assert prim(graph, "G") == ([("G", "F", 1), ("F", "E", 4), ("E", "D", 2),
                                 ("D", "C", 1), ("C", "A", 3), ("A", "B", 2)], 13)
    cheap_be = [(u, v, 1 if (u, v) == ("B", "E") else w) for u, v, w in edges]
    q2_mst, q2_total, _ = kruskal(vertices, cheap_be)
    assert [(u, v) for u, v, _ in q2_mst] == [("B", "E"), ("C", "D"), ("F", "G"),
                                             ("A", "B"), ("D", "E"), ("E", "F")]
    assert q2_total == 11
    tie_bg = [(u, v, 4 if (u, v) == ("B", "G") else w) for u, v, w in edges]
    with_ef = kruskal(vertices, [e for e in tie_bg if (e[0], e[1]) != ("B", "G")])[0]
    with_bg = kruskal(vertices, [e for e in tie_bg if (e[0], e[1]) != ("E", "F")])[0]
    assert kruskal(vertices, tie_bg)[1] == 13
    assert ("E", "F", 4) in with_ef and ("B", "G", 4) in with_bg
    assert sum(w for *_, w in with_ef) == sum(w for *_, w in with_bg) == 13

    # Edge cases.
    assert kruskal(["x"], []) == ([], 0, [])
    assert prim({"x": {}}, "x") == ([], 0)
    forest, ftotal, _ = kruskal([1, 2, 3, 4], [(1, 2, 5), (3, 4, 1)])
    assert len(forest) == 2 and ftotal == 6               # spanning forest
    assert prim(to_adjacency([(1, 2, 5), (3, 4, 1)]), 1) == ([(1, 2, 5)], 5)

    # Random connected graphs: Kruskal == Prim == brute force over every
    # subset of V-1 edges that forms a spanning tree.
    def is_spanning_tree(n: int, chosen: tuple[Edge, ...]) -> bool:
        d = DisjointSet()
        for i in range(n):
            d.make_set(i)
        return all(d.union(u, v) for u, v, _ in chosen)

    rng = random.Random(5)
    for _ in range(150):
        n = rng.randint(2, 6)
        es = [(i, rng.randrange(i), rng.randint(1, 9)) for i in range(1, n)]  # a tree
        for u, v in itertools.combinations(range(n), 2):
            if rng.random() < 0.5 and not any({a, b} == {u, v} for a, b, _ in es):
                es.append((u, v, rng.randint(1, 9)))
        best = min(sum(w for _, _, w in c)
                   for c in itertools.combinations(es, n - 1) if is_spanning_tree(n, c))
        k_edges, k_total, _ = kruskal(list(range(n)), es)
        p_edges, p_total = prim(to_adjacency(es), 0)
        assert k_total == p_total == best
        assert len(k_edges) == len(p_edges) == n - 1

    print("mst.py: all tests passed")
