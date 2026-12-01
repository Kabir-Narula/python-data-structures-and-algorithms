---
id: intro-to-graphs
title: "Graphs"
sidebar_position: 35
description: "An introduction to Graphs"
---

# Graphs

A graph are made up of a set of vertices and edges that form connections between vertices. If the edges are directed, the graph is sometimes called a digraph. Graphs can be used to model data where we are interested in connections and relationships between data.

- flight routes between cities
- social media follower counts
- and more...

In this section of the notes we will define what a graph is and how the graph can be represented programmatically.

:::info Added for the Python edition
Python has no built-in graph type, but a few standard tools cover everything in this section.
:::

- **`dict` and `list`** are enough to store a graph: `{"A": ["B", "C"], ...}` maps each vertex to its neighbours (an adjacency list), and a list of lists can hold an adjacency matrix.
- **`collections.deque`** is the queue used by breadth-first search.
- **`heapq`** is the priority queue (min-heap) used by Dijkstra's algorithm and Prim's algorithm.
- For real projects, the third-party [NetworkX](https://networkx.org/) library provides ready-made graph classes and algorithms. In this course we write the algorithms ourselves so we can see how they work.

All of the Python code for this section is in the `code/G-Graphs/` folder, and every file tests itself when you run it with `python`.
