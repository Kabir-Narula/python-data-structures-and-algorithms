---
id: dijkstra
title: "Dijkstra's Algorithm"
sidebar_position: 38
description: "Dijkstra's algorithm"
---

# Dijkstra's Algorithm

Dijkstra's Algorithm is an algorithm for finding the shortest path from one vertex to every other vertex. This algorithm is an example of a ***greedy algorithm.*** Greedy algorithms are algorithms that find a solution by picking the best solution encountered thus far and expand on the solution. Dijkstra's Algorithm was first conceived by Edsger W. Dijkstra.

The general algorithm can be described as follows:

1. Start at the chosen vertex (we'll call it v1).
2. Store the cost to travel to each vertex that can be reached directly from v1.
3. Next look at the vertex that is least costly to reach from v1 (we'll call this vertex v2 for this example).
4. For each vertex that is reachable from v2, find the total cost to that vertex starting from v1 (we want the total cost, not just the lowest cost from v2). Update the cost of travel to these vertices if it is lower than the current known cost.
5. Pick the next lowest cost and continue.

## Example

Consider the following graph (non-directed)

![Graph for Dijkstra&#39;s shortest path example](./images/graph4.png)

### Initial state

We will use Dijkstra's algorithm to find the shortest distance from **A** to every other vertex. To track how we are doing, we will create a table that will track the shortest distances from A we have encountered so far as well as the "previous" node in the path (so if we follow all previous nodes, we end up back at **A**). We also track whether we "know" about the shortest path from **A** to each node... that is, have we already been able to find the shortest path to that node from **A**. Currently (at the beginning,) we do not know which nodes are reachable from A so we store infinity into every spot other than A. The cost of getting to A from A is 0. Initially the table looks like this:

| Vertex | Shortest Distance from A | Previous Vertex | Known |
|---|---|---|---|
| A | 0 |  | false |
| B | $\infty$ |  | false |
| C | $\infty$ |  | false |
| D | $\infty$ |  | false |
| E | $\infty$ |  | false |

### Expand A

Now, starting from **A**, there are two vertices that reachable, **B** and **E**

We store the total distance from **A** into the table for both these vertices if it is less than the shortest distance so far. At this point, **A** is now known as we have considered all its neighbours

| Vertex | Shortest Distance from A | Previous Vertex | Known |
|---|---|---|---|
| A | 0 |  | **true** |
| B | $\textbf{7}$ | **A** | false |
| C | $\infty$ |  | false |
| D | $\infty$ |  | false |
| E | $\textbf{3}$ | **A** | false |

### Expand E

Now, we continue from here by considering the unknown vertex that has the shortest distance to **A**. In this case it is 3 (smallest in distance table with a false value in known). In implementation, we actually would use a priority queue (heap) to store the vertex with its distance and simply dequeue the smallest distance and check that the vertex was still unknown.

In any case, we are going to now consider **E**. From **E** the unknown neighbours are **B** and **D**. The distance to **D** (from A) is 5 (3 + 2). The distance to **B** is 4 (3 + 1). Now, The value stored previously for D was $\infty$ so we replace that with 5. The distance to **B** was 7, so we replace that also. We also mark that E is now known

| Vertex | Shortest Distance from A | Previous Vertex | Known |
|---|---|---|---|
| A | 0 |  | true |
| B | $\textbf{4}$ | **E** | false |
| C | $\infty$ |  | false |
| D | $\textbf{5}$ | **E** | false |
| E | $3$ | A | **true** |

### Expand B

The next vertex we consider is the one with the shortest distance to A that is still not known. This is now B.

From B, we can reach unknown neighbours C and D. The distance to C (from A) is 10 (4+6). The distance to D (from A) is 6 (4 + 2). The value stored in the table for C was $\infty$ so we replace that. The value stored in D was 5, so that entry is not replaced because this new distance is NOT smaller.

| Vertex | Shortest Distance from A | Previous Vertex | Known |
|---|---|---|---|
| A | 0 |  | true |
| B | $4$ | E | **true** |
| C | $\textbf{10}$ | **B** | false |
| D | $5$ | E | false |
| E | $3$ | A | true |

### Expand D

The next vertex that with the smallest distance to A that is unknown is D. From D, there is only one unknown vertex (C). The distance to C is 9 (5 + 4). As this is smaller than what is stored, we will update the table

| Vertex | Shortest Distance from A | Previous Vertex | Known |
|---|---|---|---|
| A | 0 |  | true |
| B | $4$ | E | true |
| C | $\textbf{9}$ | **D** | false |
| D | $5$ | E | **true** |
| E | $3$ | A | true |

### Expand C

The only vertex left is C. From C, there are no unknown neighbours so we mark C as known and we are done.

| Vertex | Shortest Distance from A | Previous Vertex | Known |
|---|---|---|---|
| A | 0 |  | true |
| B | $4$ | E | true |
| C | $9$ | D | true |
| D | $5$ | E | true |
| E | $3$ | A | true |

### Shortest path

To find the shortest distance to A, we simply need to look it up in the final table.

However, if we want to find the shortest path it isn't so simple as a look up. We actually need to work away backwards by looking up the previous vertices. For example, to find shortest path from A to C, we see that C's previous was D. D's previous was E. E's previous was A. Thus, the path is:

A --\> E --\> D --\> C

## Python implementation

:::info Added for the Python edition
This section implements Dijkstra's algorithm in Python twice (once following the table walkthrough, once with a heap) and checks both against the example above.
:::

The graph is stored as a dictionary of dictionaries, `graph[u][v] = weight`. Because the example graph is non-directed, every edge is stored in both directions:

```python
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
```

### Version 1: following the table

This version keeps the same three columns as the tables in the walkthrough (`distance`, `previous` and `known`) in three dictionaries. Each round scans all the unknown vertices to find the one with the smallest distance, marks it known, and updates its unknown neighbours. After each expansion it saves a copy of the whole table, so we can compare it with the notes.

```python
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
```

`math.inf` plays the role of $\infty$: it compares greater than every number, and `math.inf + 5` is still `math.inf`. `_check_weights` (in the full file) raises `ValueError` if any edge weight is negative.

Running it on the example graph:

```python
graph = undirected_graph([("A", "B", 7), ("A", "E", 3), ("B", "E", 1),
                          ("B", "C", 6), ("B", "D", 2), ("C", "D", 4),
                          ("D", "E", 2)])
graph = {v: graph[v] for v in "ABCDE"}          # print rows in A..E order
distance, previous, steps = dijkstra_table(graph, "A")
print(format_table(steps[-1]))
print(" --> ".join(shortest_path(previous, "A", "C")))
```

Output (`format_table` is a small printing helper in the full file):

```text
Vertex | Distance | Previous | Known
A      | 0        |          | True
B      | 4        | E        | True
C      | 9        | D        | True
D      | 5        | E        | True
E      | 3        | A        | True
A --> E --> D --> C
```

The five snapshots in `steps` are exactly the five tables in the walkthrough ("Expand A" to "Expand C"); `code/G-Graphs/dijkstra.py` asserts every row of every one of them.

### Version 2: using a priority queue (`heapq`)

The walkthrough mentions that in an implementation we would use a priority queue (heap) to find the unknown vertex with the smallest distance, instead of scanning the whole table. Python's [`heapq`](https://docs.python.org/3/library/heapq.html) module turns a regular list into a min-heap: `heappush` adds an item and `heappop` removes the smallest, both in $O(\log n)$. Tuples are compared item by item, so pushing `(distance, vertex)` pairs makes the heap ordered by distance.

`heapq` has no way to lower the priority of an item already in the heap ("decrease key"). Instead, whenever we find a shorter distance to a vertex we push a new entry for it. The old entry stays in the heap, and when it is eventually popped the vertex is already known, so we skip it. This is exactly what the notes describe: "dequeue the smallest distance and check that the vertex was still unknown".

```python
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
```

The `counter` in each heap entry breaks ties between equal distances. Without it, two entries with the same distance would be ordered by comparing the vertices themselves, which fails with a `TypeError` if the vertices are objects that can't be compared with `<`.

On the example graph, `dijkstra(graph, "A")` returns the same `distance` and `previous` dictionaries as `dijkstra_table`.

### Reconstructing the path

As in the notes, we follow the "previous" links backwards from the target until we reach the source, then reverse the list:

```python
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
```

`shortest_path(previous, "A", "C")` gives `['A', 'E', 'D', 'C']`, and `shortest_path(previous, "A", "B")` gives `['A', 'E', 'B']`. A vertex that can't be reached from the source keeps the distance `math.inf` and has no path (`None`).

The test file also runs both versions on 300 random graphs and checks them against a simple (slower) Bellman-Ford implementation, and checks that the length of every reconstructed path equals the reported distance.

## Run time

:::info Added for the Python edition
This section summarizes the run time of the two versions.
:::

| Version | Finding the next vertex | Updating distances | Total |
|---|---|---|---|
| Table scan (version 1) | $O(V)$ each time, $V$ times | $O(1)$ per edge | $O(V^2)$ |
| Binary heap (version 2) | $O(\log V)$ per pop | $O(\log V)$ per push, at most one push per edge | $O((V + E)\log V)$ |

For a sparse graph (E about the same as V), the heap version is much faster. For a very dense graph (E close to $V^2$), $O(V^2)$ is actually better than $O(V^2 \log V)$, so the simple table scan wins. With lazy deletion the heap can hold up to $E$ entries, but since $\log E \le 2 \log V$, the bound is the same.

:::caution Negative edge weights
Dijkstra's algorithm assumes all edge weights are non-negative. Once a vertex is marked known it is never updated again, which is only safe if no later path can be cheaper. Consider the directed edges A to B (weight 1), A to C (weight 2) and C to B (weight -2). Dijkstra's algorithm marks B known with distance 1, but the path A, C, B costs 0. For graphs with negative weights use the Bellman-Ford algorithm, which runs in $O(VE)$. Both implementations here raise `ValueError` if they see a negative weight.
:::

## Practice questions

:::info Added for the Python edition
These questions let you check your understanding of this page.
:::

1. Run Dijkstra's algorithm by hand on the example graph starting from C. In what order do the vertices become known, and what are the final distances?
2. In the "Expand B" step, the distance to D through B (6) was not smaller than the stored distance (5). What would the table look like if the edge B to D had weight 0 instead of 2?
3. Why is it safe to skip a popped heap entry when its vertex is already known?
4. Modify `dijkstra` so that it stops as soon as a given target vertex becomes known. Why is that correct?

:::tip Answers
1. C (0), D (4), then B and E both at distance 6 (the order between them depends on tie-breaking), then A (9). Final distances: A 9, B 6, C 0, D 4, E 6.
2. From B, D would be reached with distance 4 + 0 = 4 < 5, so D's row would become distance 4, previous B. Then C would be updated from D to 4 + 4 = 8, so the shortest path to C would be A, E, B, D, C with length 8.
3. A vertex becomes known the first time it is popped, and at that moment its distance is final. Any later entry for the same vertex holds a larger (or equal) distance from before an update, so it carries no new information.
4. Add `if u == target: break` right after `known.add(u)`. When a vertex is popped, its distance is already the shortest possible (that is the greedy property), so nothing processed later can improve it.
:::
