---
id: definitions
title: "Graph Definition"
sidebar_position: 36
description: "An introduction to Graphs"
---

# Graph Definition

The formal definition of a graph is as follows:

A Graph $G=(V,E)$ is made up made of a set of vertices $V=\{v_1, v_2, v_3, \dots\}$ and edges $E =\{e_1,e_2, e_3, \dots\}$. Each edge in $E$ defines a connection between $(u,v)$, where $u,v \in V$

Basically this means that a graph is made up of vertices and edges. Each edge connects two of the vertices together. A graph is represented visually as follows:

![](./images/graph0.png)

## Vertices

A vertex in a graph represents some type of object. The full graph is about relationships between these objects. For example, suppose you wanted to represent the flights between various airports for an airline. the airports would each be represented by a vertex.

When we look at a graph, we typically label each vertex. For example:

![](./images/graph0.png)

This graph has vertices A, B, C, D, E, F and G. If we were to represent the objects involved with a specific problem, we would store information about each object into records and store them into a table.

:::info

Note that the vertex labels A,B,C etc. are just labels. These labels are used to refer to the vertices in the diagram... in reality we don't necessarily store/name labels in this manner. Often vertices are just identified by a number or has some other identifying feature.

:::

## Edges

Edges represent a connection between two vertices.

Aside from identifying a connection between vertices, edges can also have weights. For example:

![](./images/graph1.png)

The weights on an edge can act in a way to serve as information about the nature of the connection between two vertices. For example, each vertex can represent a city and the weights, the distance between the cities.

Aside for weights, an edge may also include a direction. Graphs where edges have directions are also called a digraph. The following graph has both weights and direction:

![](./images/graph2.png)

## Other Definitions

- adjacent - Given two nodes A and B. B is adjacent to A if there is a connection from A to B. In a digraph if B is adjacent to A, it doesn't mean that A is automatically adjacent to B.
- edge weight/edge cost - a value associated with a connection between two nodes
- path - a ordered sequence of vertices where a connection must exist between consecutive pairs in the sequence.
- simplepath - every vertex in path is distinct
- path length - the number of the edges in a path.
- cycle - a path where the starting and ending node is the same
- strongly connected - If there exists some path from every vertex to every other vertex, the graph is strongly connected.
- weakly connected - if we take away the direction of the edges and there exists a path from every node to every other node, the digraph is weakly connected.

## The definitions in Python

:::info Added for the Python edition
This section expresses the definitions above as small Python functions.
:::

A quick way to write down a weighted graph in Python is a dictionary that maps each vertex to another dictionary of `{neighbour: weight}`. For a digraph, `graph[u]` holds only the edges that leave `u`. Here is the weighted digraph from the Edges section above:

```python
digraph: WeightedGraph = {
    "A": {"B": 2}, "B": {"E": 4}, "C": {"A": 3}, "D": {"C": 1},
    "E": {"D": 2, "F": 4}, "F": {"E": 3, "G": 1}, "G": {"B": 5},
}
```

Each definition then becomes a short function:

```python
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
```

For example, in the digraph above:

- B is adjacent to A (there is an edge A to B), but A is not adjacent to B.
- A, B, E, D is a simple path with path length 3 and a total edge weight of 2 + 4 + 2 = 8.
- A, C is not a path, because there is no edge from A to C.
- A, B, E, D, C, A is a cycle (total weight 12). It is not a simple path, because A appears twice.
- The digraph is strongly connected: following A, B, E, D, C, A and E, F, G, B, every vertex can reach every other vertex. If the edge from C to A were removed, nothing could get back to A, so the graph would only be weakly connected.

These functions are tested in `code/G-Graphs/graph_definitions.py`. Checking whether a graph is strongly or weakly connected needs a graph traversal; `is_strongly_connected` and `is_weakly_connected` in `code/G-Graphs/graph_traversal.py` do this with breadth-first search (see the Representation page).
