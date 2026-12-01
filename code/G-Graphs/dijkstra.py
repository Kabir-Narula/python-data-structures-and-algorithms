"""Dijkstra's shortest path algorithm.

Two versions:

* ``dijkstra_table`` - the table-based walkthrough from the notes: every
  round scans for the unknown vertex with the smallest distance.  O(V^2).
* ``dijkstra``       - the priority-queue (heapq) version.  O((V + E) log V).

Graphs are dicts mapping vertex -> {neighbour: weight}.
Edge weights must be non-negative.
"""
from __future__ import annotations

import heapq
import math
from typing import Hashable

WeightedGraph = dict[Hashable, dict[Hashable, float]]
Row = tuple[float, Hashable | None, bool]          # (distance, previous, known)


def undirected_graph(edges: list[tuple[Hashable, Hashable, float]]) -> WeightedGraph:
    """Build an undirected weighted graph from (u, v, weight) triples."""
    graph: WeightedGraph = {}
    for u, v, w in edges:
        graph.setdefault(u, {})[v] = w
        graph.setdefault(v, {})[u] = w
    return graph


def _check_weights(graph: WeightedGraph) -> None:
    for u, nbrs in graph.items():
        for v, w in nbrs.items():
            if w < 0:
                raise ValueError(f"negative edge {u}->{v}: Dijkstra needs weights >= 0")


def dijkstra_table(
    graph: WeightedGraph, source: Hashable
) -> tuple[dict[Hashable, float], dict[Hashable, Hashable | None], list[dict[Hashable, Row]]]:
    """Table-based Dijkstra exactly as in the notes' walkthrough.

    Returns (distance, previous, snapshots) where snapshots[i] is a copy of
    the whole table after the i-th vertex has been expanded.
    """
    _check_weights(graph)
    distance = {v: math.inf for v in graph}
    previous: dict[Hashable, Hashable | None] = {v: None for v in graph}
    known = {v: False for v in graph}
    distance[source] = 0
    snapshots = []

    for _ in range(len(graph)):
        # Pick the unknown vertex with the smallest distance: O(V) scan.
        u = min((v for v in graph if not known[v]), key=lambda v: distance[v])
        if distance[u] == math.inf:
            break                                   # the rest are unreachable
        known[u] = True
        for v, w in graph[u].items():
            if not known[v] and distance[u] + w < distance[v]:
                distance[v] = distance[u] + w       # found a shorter route
                previous[v] = u
        snapshots.append({v: (distance[v], previous[v], known[v]) for v in graph})
    return distance, previous, snapshots


def dijkstra(
    graph: WeightedGraph, source: Hashable
) -> tuple[dict[Hashable, float], dict[Hashable, Hashable | None]]:
    """Priority-queue Dijkstra using heapq.  O((V + E) log V).

    heapq has no "decrease key" operation, so when a shorter distance is
    found we simply push a new (distance, vertex) entry.  Old entries stay
    in the heap; when one is popped for a vertex that is already known it
    is skipped ("lazy deletion").
    """
    _check_weights(graph)
    distance = {v: math.inf for v in graph}
    previous: dict[Hashable, Hashable | None] = {v: None for v in graph}
    distance[source] = 0
    known: set[Hashable] = set()
    heap: list[tuple[float, int, Hashable]] = [(0, 0, source)]
    counter = 1          # tie-breaker so vertices themselves are never compared

    while heap:
        d, _, u = heapq.heappop(heap)
        if u in known:
            continue                                # stale entry
        known.add(u)
        for v, w in graph[u].items():
            if v not in known and d + w < distance[v]:
                distance[v] = d + w
                previous[v] = u
                heapq.heappush(heap, (distance[v], counter, v))
                counter += 1
    return distance, previous


def shortest_path(
    previous: dict[Hashable, Hashable | None], source: Hashable, target: Hashable
) -> list[Hashable] | None:
    """Follow the previous-vertex links back from target to source."""
    if target != source and previous.get(target) is None:
        return None                                 # target is unreachable
    path = [target]
    while path[-1] != source:
        path.append(previous[path[-1]])
    path.reverse()
    return path


def format_table(table: dict[Hashable, Row]) -> str:
    lines = ["Vertex | Distance | Previous | Known"]
    for v, (d, p, k) in table.items():
        dist = "inf" if d == math.inf else str(d)
        lines.append(f"{v!s:6} | {dist:8} | {'' if p is None else p!s:8} | {k}")
    return "\n".join(lines)


def _bellman_ford(graph: WeightedGraph, source: Hashable) -> dict[Hashable, float]:
    """Slow O(VE) reference implementation used only to test dijkstra()."""
    dist = {v: math.inf for v in graph}
    dist[source] = 0
    for _ in range(len(graph) - 1):
        for u in graph:
            for v, w in graph[u].items():
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
    return dist


if __name__ == "__main__":
    import random

    # The example graph from the notes.
    graph = undirected_graph([("A", "B", 7), ("A", "E", 3), ("B", "E", 1),
                              ("B", "C", 6), ("B", "D", 2), ("C", "D", 4),
                              ("D", "E", 2)])
    graph = {v: graph[v] for v in "ABCDE"}          # print rows in A..E order
    distance, previous, steps = dijkstra_table(graph, "A")

    inf, T, F = math.inf, True, False
    expected_steps = [
        # Expand A
        {"A": (0, None, T), "B": (7, "A", F), "C": (inf, None, F), "D": (inf, None, F), "E": (3, "A", F)},
        # Expand E
        {"A": (0, None, T), "B": (4, "E", F), "C": (inf, None, F), "D": (5, "E", F), "E": (3, "A", T)},
        # Expand B
        {"A": (0, None, T), "B": (4, "E", T), "C": (10, "B", F), "D": (5, "E", F), "E": (3, "A", T)},
        # Expand D
        {"A": (0, None, T), "B": (4, "E", T), "C": (9, "D", F), "D": (5, "E", T), "E": (3, "A", T)},
        # Expand C
        {"A": (0, None, T), "B": (4, "E", T), "C": (9, "D", T), "D": (5, "E", T), "E": (3, "A", T)},
    ]
    assert steps == expected_steps
    print(format_table(steps[-1]))
    assert distance == {"A": 0, "B": 4, "C": 9, "D": 5, "E": 3}
    assert shortest_path(previous, "A", "C") == ["A", "E", "D", "C"]
    print(" --> ".join(shortest_path(previous, "A", "C")))

    # The heap version gives the same answer.
    d2, p2 = dijkstra(graph, "A")
    assert d2 == distance and p2 == previous
    assert shortest_path(p2, "A", "A") == ["A"]
    assert shortest_path(p2, "A", "B") == ["A", "E", "B"]

    # Practice question answers: start from C; and edge B-D with weight 0.
    assert dijkstra(graph, "C")[0] == {"A": 9, "B": 6, "C": 0, "D": 4, "E": 6}
    zero = {u: dict(nbrs) for u, nbrs in graph.items()}
    zero["B"]["D"] = zero["D"]["B"] = 0
    dz, pz = dijkstra(zero, "A")
    assert dz["D"] == 4 and pz["D"] == "B" and dz["C"] == 8
    assert shortest_path(pz, "A", "C") == ["A", "E", "B", "D", "C"]

    # Unreachable vertices keep distance infinity and have no path.
    g2 = {"s": {"t": 1}, "t": {}, "x": {"y": 2}, "y": {}}   # directed
    for fn in (dijkstra, lambda g, s: dijkstra_table(g, s)[:2]):
        d, p = fn(g2, "s")
        assert d == {"s": 0, "t": 1, "x": inf, "y": inf}
        assert shortest_path(p, "s", "y") is None and shortest_path(p, "s", "t") == ["s", "t"]

    # Negative weights are rejected.
    try:
        dijkstra({"a": {"b": -1}, "b": {}}, "a")
        raise AssertionError("expected ValueError")
    except ValueError:
        pass

    # Random graphs: both versions agree with Bellman-Ford, and every
    # reconstructed path really has the reported length.
    rng = random.Random(3)
    for _ in range(300):
        n = rng.randint(1, 12)
        g: WeightedGraph = {i: {} for i in range(n)}
        for _ in range(rng.randint(0, 3 * n)):
            u, v = rng.randrange(n), rng.randrange(n)
            if u != v:
                g[u][v] = rng.randint(0, 20)
        ref = _bellman_ford(g, 0)
        dh, ph = dijkstra(g, 0)
        dt, pt, _ = dijkstra_table(g, 0)
        assert dh == ref and dt == ref
        for t in g:
            path = shortest_path(ph, 0, t)
            if ref[t] == inf:
                assert path is None
            else:
                assert sum(g[a][b] for a, b in zip(path, path[1:])) == ref[t]

    print("dijkstra.py: all tests passed")
