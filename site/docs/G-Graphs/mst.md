---
id: mst
title: "Minimum Spanning Trees"
sidebar_position: 39
description: "Minimum Spanning Tree"
---

# Minimum Spanning Trees

A spanning tree is a connected, acyclic subgraph of a graph $G=(V,E)$. That is it is the subset of edges that are connected and acyclic. If G itself is not connected, then we can generalize this to a spanning forest.

A minimum spanning tree (MST) of a graph $G=(V,E)$ with weight function $w(e)$ for each $e \in E$, is a spanning tree that has the smallest total weight.

## How to find a minimum spanning tree

To find an MST, we can either start with every edge in the graph and remove edges till we get an MST or we can select edges till we form an MST.

For the removal method, we can start out with every edge in the graph and start eliminating the edges with the highest weights. An edge can be removed as long as we don't disconnect some vertex (ie if that is the only edge to a vertex, we can't remove it). We keep removing edges until we have an MST. However, this is not practical. If there are n nodes in a graph, a spanning tree has n-1 edges. potentially there are ${(n)(n-1)\over2}$ edges in total. This means that any algorithm that finds an MST in this manner would end up with worst case $\Omega (n^2)$

Instead of removing edges, we can find the MST by building the MST instead. The general generic algorithm for doing this is as follows:

```text
greedyMST(G=(V,E)){
    T=[];  //empty set of edges
    while(T is not an MST){
        find an edge e from E that is safe for T
        add e to T
    }
}
```

Now... this is a very generic algorithm and there are parts not yet defined. Lets start with looking for an $e$ being safe for T. An edge e is safe for T iff adding e to T makes T subset of some MST of G. Of course... problem is how do we know if e is part of some MST of G when that is exactly what this function is suppose to find?

:::info

Theorem: If G is a connected, undirected weighted graph and T is a subset of some MST of G and e is any edge of minimum weight that are in different connected components of T, then adding e is safe for T (See text for proof)

:::

### Kruskal's Algorithm

Kruskal's algorithm starts by sorting edges according to weights. It then picks the smallest edge out and adds it to T only if the end points are in different connected components. If we use something like a BFS or DFS to find connected components, it will be very slow. Instead, what we can do is use a disjoint set

```text
KruskalsMST(G=(V,E)){
    T=[];  //set of edges that form MST, initially empty
    sort edges in E by its weight

    //create a set for each vertex
    for(each vertex v in V) {
        makeSet(v);
    }

    for(each edge e=(u,v) in E){
        //find reps for endpoints of edge
        ep1=findSet(u);
        ep2=findSet(v);

        //if different reps then they are not in same set
        if(ep1!=ep2){
            //union them the set together
            union(ep1,ep2);

            //add e to the result
            add e to T;
        }
    }
}
```

#### Example

So let us consider the following graph:

![](./images/graph1.png)

Given the graph above, the edges sorted in non-descending order by weight are: (C,D), (F,G), (A,B),(D,E),(A,C), (B,E), (E,F),(B,G). We will exam the edges in this order in the example below

| Step # | graph, T shown in yellow | Disjoint Sets | Comments |
|---|---|---|---|
| Initial | ![](./images/kruskals1.png) T= | {A}, {B}, {C}, {D},{E},{F},{G} | every vert is in its own disjoint set, initial MST is empty |
| 1 | ![](./images/kruskals2.png) T={(C,D)} | {A}, {B}, {C,D}, {E},{F},{G} | (C,D) is added first. They were in different disjoint sets |
| 2 | ![](./images/kruskals3.png) T={(C,D), (F,G)} | {A}, {B}, {C,D}, {E},{F,G} | (F,G) is added next. They were not in the same disjoint set |
| 3 | ![](./images/kruskals4.png) T={(C,D), (F,G),(A,B)} | {A,B}, {C,D}, {E},{F,G} | (A,B) is added next as they were not in the same disjoint set |
| 4 | ![](./images/kruskals5.png) T={(C,D), (F,G),(A,B),(D,E)} | {A,B}, {C,D,E}, {F,G} | (D,E) is added next as they were not in the same disjoint set |
| 5 | ![](./images/kruskals6.png) T={(C,D), (F,G),(A,B),(D,E),(A,C)} | {A,B,C,D,E}, {F,G} | (A,C) is added next, they were not in the same disjoint set |
| 6 | ![](./images/kruskals7.png) T={(C,D), (F,G),(A,B),(D,E),(A,C)} | {A,B,C,D,E,F,G} | (B,E) was next but not added because B and E are in same disjoint instead. |

We next consider (E,F) and as they are in different sets we connect them. (B,G) are in same disjoint set so we are now done

:::info Added for the Python edition
A clarification of step 6: the picture and the disjoint sets in that row already show the result after (E,F) has been added. The final MST is T={(C,D), (F,G), (A,B), (D,E), (A,C), (E,F)} with total weight 1 + 1 + 2 + 2 + 3 + 4 = 13.
:::

### Prim's Algorithm

We pick a vertex $v \in V$ to be the "root" of the MST. After that we simply grow the tree by joining isolated vertices one at a time. An isolated vertex is any vertex that isn't part of the MST yet picking the smallest edge weight. To support this, we will use a MinHeap. We queue into this heap edges that will connect an isolated vertex with the current MST. We use infinity if there is no direct edge yet to any vertex in the MST

| Step | Graph | Heap (vertex, parent, weight to parent), listed with by priority (smaller weight) | Comments |
|---|---|---|---|
| Initial | ![](./images/prims1.png) | (A, NIL,0),(B, NIL,-),(C, NIL,-),(D, NIL,-),(E, NIL,-),(F, NIL,-),(G, NIL,-) | Initial state. pick A as root |
| 1 | ![](./images/prims1.png) T={} | (B, A,2),(C, A,3),(D, NIL,-),(E, NIL,-),(F, NIL,-),(G, NIL,-) | update edge weights, parents of B and C |
| 2 | ![](./images/prims2.png)T={(A,B)} | (C, A, 3),(E, B, 4),(G, B, 5),(D, NIL,-),(F, NIL,-) | Take out vertex with smallest weight(B) and add edge to its parent to the MST. update edge weights and parents of E and G |
| 3 | ![](./images/prims3.png) T={(A,B), (A,C)} | (D, C, 1),(E, B, 4),(G, B, 5),(F, NIL,-) | Take out vertex with smallest weight (C) and add edge to its parent to the MST. update edge weights and parent of D. |
| 4 | ![](./images/prims4.png) T={(A,B),(A,C),(C,D)} | (E, D, 2),(G, B, 5),(F, NIL,-) | Take out vertex with smallest weight (D) and add edge to its parent to the MST. update edge weights and parent of E because cost to E is less going through D and not B. |
| 5 | ![](./images/prims5.png) T={(A,B),(A,C),(C,D),(D,E)} | (F, E, 4),(G, B, 5) | Take out vertex with smallest weight (E) and add edge to its parent to the MST. update edge weights and parent of F |
| 6 | ![](./images/prims6.png) T={(A,B),(A,C),(C,D),(D,E),(E,F)} | (G, F, 1) | Take out vertex with smallest weight (F) and add edge to its parent to the MST. update edge weights and parent of G because cost to G is less going through F and not B. |
| 7 | ![](./images/prims7.png) T={(A,B),(A,C),(C,D),(D,E),(E,F),(F,G)} | empty | Take out vertex with smallest weight (G) and add edge to its parent to the MST. |

## Python implementation

:::info Added for the Python edition
This section implements the disjoint set, Kruskal's algorithm and Prim's algorithm in Python and checks them against the examples above.
:::

### Disjoint set (union-find)

Kruskal's algorithm needs the three disjoint set operations from the pseudocode: `makeSet`, `findSet` and `union`. Each set is stored as a tree: every element points to a parent, and the root of the tree is the set's representative. Two standard improvements keep the trees very shallow:

- **union by rank**: when joining two trees, attach the shorter one under the root of the taller one.
- **path compression**: after `find_set` walks up to the root, it makes every element it passed point straight at the root.

With both, any sequence of operations takes $O(\alpha(n))$ amortized time per operation, where $\alpha$ is the inverse Ackermann function, which is at most 4 for any input that could ever fit in a computer.

```python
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
```

`find_set` is written with loops rather than recursion so that a long chain of parents can never hit Python's recursion limit.

### Kruskal's algorithm

This follows the `KruskalsMST` pseudocode line by line. Python's `sorted` is stable, so edges with equal weights stay in the order they were given.

```python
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
```

One small addition to the pseudocode: a spanning tree of $V$ vertices has exactly $V - 1$ edges, so the loop stops as soon as it has that many.

Running it on the example graph:

```python
vertices = list("ABCDEFG")
edges = [("A", "B", 2), ("A", "C", 3), ("B", "E", 4), ("B", "G", 5),
         ("C", "D", 1), ("D", "E", 2), ("E", "F", 4), ("F", "G", 1)]
mst, total, log = kruskal(vertices, edges)
print("\n".join(log))
```

Output:

```text
add (C,D) w=1
add (F,G) w=1
add (A,B) w=2
add (D,E) w=2
add (A,C) w=3
skip (B,E) w=4: same set
add (E,F) w=4
```

This is the same order as the table above, and `total` is 13. Because (E,F) completes the tree with 6 edges, the code never needs to look at (B,G). The test file also checks that the disjoint sets after every step match the "Disjoint Sets" column of the table.

### Prim's algorithm

The table above uses a min-heap that supports changing a vertex's priority (its weight to the tree) in place. Python's `heapq` can't do that, so we use the same trick as in Dijkstra's algorithm: whenever we find a cheaper edge to a vertex, we push a new `(weight, vertex, parent)` entry, and when an entry is popped for a vertex that is already in the tree, we skip it. The `best` dictionary plays the role of the "weight to parent" column, and vertices that have never been reached are simply not in the heap yet (the "-" entries in the table).

```python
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
```

Running it on the same graph from root A:

```python
graph = to_adjacency(edges)
pmst, ptotal = prim(graph, "A")
print("Prim:", pmst, "total", ptotal)
```

Output:

```text
Prim: [('A', 'B', 2), ('A', 'C', 3), ('C', 'D', 1), ('D', 'E', 2), ('E', 'F', 4), ('F', 'G', 1)] total 13
```

The edges are added in exactly the order of steps 2 to 7 in the table. In step 4 the heap holds two entries for E, `(4, E, B)` and `(2, E, D)`; the cheaper one is popped first and the other is skipped later, which has the same effect as the table's "update edge weights and parent of E". `to_adjacency` (in the full file) converts the edge list into a `{vertex: {neighbour: weight}}` dictionary.

All of this code is in `code/G-Graphs/mst.py`. Its tests also run both algorithms on 150 random graphs and compare their totals with a brute-force search over every possible spanning tree.

### Run time

| Algorithm | Main cost | Total |
|---|---|---|
| Kruskal's | sorting the edges, plus $E$ near-constant `find_set` calls | $O(E \log E) = O(E \log V)$ |
| Prim's with a binary heap (`heapq`) | up to $E$ pushes and pops | $O(E \log V)$ |
| Prim's with an adjacency matrix and no heap | $V$ rounds of an $O(V)$ scan | $O(V^2)$ |

($O(E \log E) = O(E \log V)$ because $E \le V^2$, so $\log E \le 2 \log V$.) Kruskal's is natural when the graph is given as a list of edges. Prim's is natural with an adjacency list and only spans the root's component, while Kruskal's produces a spanning forest when the graph is not connected.

## Practice questions

:::info Added for the Python edition
These questions let you check your understanding of this page.
:::

1. Run Prim's algorithm on the example graph starting from G. In what order are the edges added? Is the total weight the same?
2. If the weight of edge (B,E) were changed from 4 to 1, which edges would Kruskal's algorithm choose?
3. Why does Kruskal's algorithm skip an edge whose endpoints are already in the same disjoint set?
4. Can a graph have more than one minimum spanning tree? Give an example from the graph on this page.

:::tip Answers
1. (G,F) 1, (F,E) 4, (E,D) 2, (D,C) 1, (C,A) 3, (A,B) 2. When A joins, the edge (A,B) of weight 2 is cheaper than B's previous best edge (E,B) of weight 4, so B's parent changes to A. The total is again 13: every MST of a graph has the same total weight.
2. Sorted order starts (B,E) 1, (C,D) 1, (F,G) 1, then (A,B) 2, (D,E) 2. Kruskal's picks (B,E), (C,D), (F,G), (A,B), (D,E), skips (A,C) (A, B, E, D, C are already connected), takes (E,F) 4 and skips (B,G). The total is 1 + 1 + 1 + 2 + 2 + 4 = 11.
3. If both endpoints are already in the same set, there is already a path between them in T, so adding the edge would create a cycle and T would no longer be a tree.
4. Yes, when there are ties. In the example, (B,E) and (E,F) both have weight 4. If (B,G) had weight 4 as well, the trees using (E,F) or (B,G) would both have total weight 13.
:::
