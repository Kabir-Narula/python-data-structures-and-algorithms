---
id: representation
title: "Representation"
sidebar_position: 37
description: "An introduction to Graphs"
---

# Representation

To store the info about a graph, there are two general approaches. We will use the following digraph in for examples in each of the following sections.

![](./images/graph2.png)

## Adjacency Matrix

An adjacency matrix is in essence a 2 dimensional array. Each index value represents a node. When given 2 nodes, you can find out whether or not they are connected by simply checking if the value in corresponding array element is 0 or not. For graphs without weights, 1 represents a connection. 0 represents a non-connection.

The graph adjancey matrix is a good represenation if the graph is dense. It is not good if the graph is sparse as many of the values in the array will be 0.

An adjacency matrix representation can provide an O(1) run time response to the question of whether two given vertices are connected (just look up in table)

|  | A-0 | B-1 | C-2 | D-3 | E-4 | F-5 | G-6 |
|---|---|---|---|---|---|---|---|
| **A-0** | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| **B-1** | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| **C-2** | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| **D-3** | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| **E-4** | 0 | 0 | 0 | 2 | 0 | 4 | 0 |
| **F-5** | 0 | 0 | 0 | 0 | 3 | 0 | 1 |
| **G-6** | 0 | 5 | 0 | 0 | 0 | 0 | 0 |

## Adjacency List

An adjacency list uses an array of linked lists to represent a graph. Each element represents a vertex and for each (other) vertex it is connected to, a node is added to its linked list. For graphs with weights each node also stores the weight of the connection to the node. Adjacency lists are much better if the graph is sparse. It takes longer to answer the question of two given vertices are connected (Must go through list to check each node) but it can better answer the question given a single vertex, which vertices are directly reachable from that vertex.

![](./images/graph3.png)

## Examples

### A graph with no weights or directions

![](./images/graph5.png)

### A graph with weights but no directions

![](./images/graph6.png)

### A graph with weights and directions

![](./images/graph7.png)

## Python implementation

:::info Added for the Python edition
This section implements both representations in Python and checks them against the digraph and table above.
:::

Vertices are numbered 0 to n-1, exactly like the A-0, B-1, ..., G-6 labels in the table. Both classes support directed and undirected graphs. An undirected edge is simply stored in both directions, which is why the adjacency matrix of an undirected graph is symmetric.

### Adjacency matrix

```python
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
```

:::caution Python pitfall
Never build a 2D list with `[[0] * n] * n`. The outer `* n` copies the *reference* to one row list `n` times, so setting `matrix[0][1] = 5` changes column 1 of every row. The list comprehension `[[0] * n for _ in range(n)]` creates `n` separate rows.
:::

### Adjacency list

The notes draw each vertex's neighbours as a linked list. In Python, a regular `list` of `(neighbour, weight)` pairs does the same job: appending is O(1) on average and iterating visits the neighbours in the order the edges were added.

```python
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
```

### Building the example digraph

```python
LABELS = "ABCDEFG"
INDEX = {label: i for i, label in enumerate(LABELS)}


def build(cls: type, edges: list[tuple[str, str, float]], directed: bool) -> AdjacencyMatrix | AdjacencyList:
    """Build a graph on vertices A-G from (from_label, to_label, weight) triples."""
    g = cls(len(LABELS), directed)
    for u, v, w in edges:
        g.add_edge(INDEX[u], INDEX[v], w)
    return g


digraph_edges = [("A", "B", 2), ("B", "E", 4), ("C", "A", 3), ("D", "C", 1),
                 ("E", "D", 2), ("E", "F", 4), ("F", "E", 3), ("F", "G", 1),
                 ("G", "B", 5)]
m = build(AdjacencyMatrix, digraph_edges, directed=True)
lst = build(AdjacencyList, digraph_edges, directed=True)
printable = {LABELS[u]: [(LABELS[v], w) for v, w in lst.neighbours(u)] for u in range(7)}
for label, nbrs in printable.items():
    print(label, "->", " -> ".join(f"{v}({w})" for v, w in nbrs))
```

`m.matrix` is exactly the table in the Adjacency Matrix section (the test file asserts this row by row), and printing the adjacency list gives the same picture as the adjacency list diagram:

```text
A -> B(2)
B -> E(4)
C -> A(3)
D -> C(1)
E -> D(2) -> F(4)
F -> E(3) -> G(1)
G -> B(5)
```

The file `code/G-Graphs/graph_representation.py` also builds the three examples above (unweighted undirected, weighted undirected, weighted directed with a self-loop) and checks that both classes always agree.

:::tip Python note
When vertices have names rather than numbers, a dictionary of dictionaries is often the most convenient adjacency list: `graph = {"A": {"B": 2}, "B": {"E": 4}, ...}`. Looking up `graph[u][v]` then answers "are u and v connected, and with what weight?" in O(1) on average, which combines the main advantage of the matrix with the small memory use of the list. The Dijkstra and MST pages use this form.
:::

### Comparing the two representations

| | Adjacency matrix | Adjacency list |
|---|---|---|
| Memory | $\Theta(V^2)$ | $\Theta(V + E)$ |
| Is there an edge u to v? | $O(1)$ | $O(\text{degree}(u))$ |
| List all neighbours of u | $\Theta(V)$ | $\Theta(\text{degree}(u))$ |
| Add an edge | $O(1)$ | $O(1)$ |
| Remove an edge | $O(1)$ | $O(\text{degree}(u))$ |
| Visit every edge | $\Theta(V^2)$ | $\Theta(V + E)$ |
| Best for | dense graphs ($E$ close to $V^2$) | sparse graphs (most real graphs) |

## Graph traversals: breadth-first and depth-first search

:::info Added for the Python edition
This section adds the two basic ways of visiting every vertex reachable from a starting vertex.
:::

Most graph algorithms are built on one of two traversals:

- **Breadth-first search (BFS)** visits the start vertex, then all of its neighbours, then all of their unvisited neighbours, and so on, in "waves" of increasing distance. It uses a queue. In an unweighted graph, BFS finds the path with the fewest edges.
- **Depth-first search (DFS)** follows one path as far as it can go, then backs up to the most recent vertex that still has an unvisited neighbour. It uses a stack, or recursion (where Python's call stack plays the role of the stack).

Both mark vertices as visited so that cycles don't make them loop forever, and both run in $O(V + E)$ time with an adjacency list.

```python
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
```

Using the unweighted, undirected graph from the Examples section (neighbours listed in alphabetical order):

```python
g: Graph = {
    "A": ["B", "C"], "B": ["A", "E", "G"], "C": ["A", "D"],
    "D": ["C", "E"], "E": ["B", "D", "F"], "F": ["E", "G"], "G": ["B", "F"],
}
print("BFS from A:", bfs(g, "A"))
print("DFS from A:", dfs_recursive(g, "A"))
```

Output:

```text
BFS from A: ['A', 'B', 'C', 'E', 'G', 'D', 'F']
DFS from A: ['A', 'B', 'E', 'D', 'C', 'F', 'G']
```

BFS visits A, then A's neighbours B and C, then the new vertices next to B (E and G) and next to C (D), and finally F. DFS goes A, B, E, D, C as deep as it can, backs up to E to reach F, and then G.

:::caution Python pitfall
`dfs_recursive` makes one nested call per vertex on the current path. Python limits recursion depth (about 1000 by default, see `sys.getrecursionlimit()`), so a long path in a big graph raises `RecursionError`. The test file shows this happening. Prefer `dfs_iterative` for large graphs, or raise the limit with `sys.setrecursionlimit()` only if you are sure the graph is small enough.
:::

`code/G-Graphs/graph_traversal.py` also contains `shortest_path_unweighted` (BFS with path reconstruction), `connected_components`, and the `is_strongly_connected` / `is_weakly_connected` checks for the definitions on the previous page.

## Practice questions

:::info Added for the Python edition
These questions let you check your understanding of this page.
:::

1. A graph has 10,000 vertices and 30,000 edges. Roughly how many entries does the adjacency matrix have, and how many `(neighbour, weight)` pairs does the adjacency list store if the graph is directed? If it is undirected?
2. Write down row E of the adjacency matrix for the "weights and directions" example graph above.
3. Starting from G in the unweighted undirected example graph (alphabetical neighbour order), list the BFS order and the DFS order.
4. Why does `bfs` mark a vertex as visited when it is added to the queue rather than when it is removed?

:::tip Answers
1. The matrix has $10{,}000^2 = 100{,}000{,}000$ entries, almost all 0. The list stores 30,000 pairs for a digraph, or 60,000 for an undirected graph (each edge is stored in both directions), plus 10,000 (possibly empty) lists.
2. `[0, 4, 0, 2, 0, 4, 0]`: E has edges to B (4), D (2) and F (4).
3. BFS: G, B, F, A, E, C, D. DFS: G, B, A, C, D, E, F.
4. Otherwise a vertex could be added to the queue several times (once by each neighbour that finds it before it is processed). It would still give the right set of vertices, but would do extra work and could report vertices more than once.
:::
