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
