---
id: intro-to-heaps
title: "Heap and Heap Sort"
sidebar_position: 41
description: "An introduction to Heaps"
---

# Heap and Heap Sort

Heap Sort is a sort based on the building and destroying of a binary heap. The binary heap is an implementation of a ***Priority Queue***. Normally, when you have a queue, the first value in is the first value out. However with a priority Queue the value that comes out of the queue next depends on the priority of that value.

Basic operations on the binary Heap include:

- insert - add an item to the binary heap
- delete - removes the item with the highest priority in the binary heap.

The idea for the Heap sort is this: put every value in the array into the binary heap using its value as the priority, then repeatedly call delete to remove the smallest/largest value and put it back into the array.

## Heaps in Python at a Glance

:::info Added for the Python edition
This section summarizes the operations covered in this chapter and how they map to Python.
:::

| Operation | Binary heap (this chapter) | Sorted Python list | Python's `heapq` module |
| --- | --- | --- | --- |
| insert | $O(\log n)$ (percolate up) | $O(n)$ (`bisect.insort` shifts elements) | `heapq.heappush`, $O(\log n)$ |
| look at highest priority item | $O(1)$ (the root, index 0) | $O(1)$ | `heap[0]`, $O(1)$ |
| delete highest priority item | $O(\log n)$ (percolate down) | $O(1)$ from the end, $O(n)$ from the front | `heapq.heappop`, $O(\log n)$ |
| build from $n$ values | $O(n)$ with heapify | $O(n \log n)$ (sort) | `heapq.heapify`, $O(n)$ |
| heap sort | $O(n \log n)$, in place | - | - |

- The next page, [Priority Queues using Binary Heaps](./binary-heaps.md), explains insert (percolate up) and delete (percolate down) and gives a complete Python `MinHeap`/`MaxHeap` class.
- The page after that, [Heapify and Heap Sort](./heap-sort.md), shows how to build a heap in place and sort with it.
- In everyday Python code you rarely write a heap class yourself: the standard library module `heapq` turns an ordinary `list` into a *min* heap using exactly the same array layout as these notes. Learning how it works inside, as this chapter does, tells you why its operations have the costs above.
