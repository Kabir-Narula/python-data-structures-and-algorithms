---
id: binary-heaps
title: "Priority Queues using Binary Heaps"
sidebar_position: 42
description: "Priority queues using binary heaps"
---

# Priority Queues using Binary Heaps

A priority queue is an abstract data type. Like queues and stacks, it is an idea, the underlying storage and access is decoupled from the functionality of a priority queue. A priority queue is similar to a queue in that you use it for ordering data. However, instead of ordering based on when something was added, you order it based on the priority value of the item. An item at the front of the priority queue (and the item that will be removed if an item is to be dequeued) is the item with the highest priority. This is the type of queues you might find in a hospital emergency room. The thing that matters more is the severity of the illness as opposed to who got there first.

If you were to implement a priority queue using a regular list, you would essentially have to maintain a sorted list (sorted by priority). This would mean the following:

1. insertions would be O(n) for sure as you would need to go through an already sorted list trying to find the right place then doing the insertion.
2. removal is from the "front" of the queue, so depending on how you do your implementation, this can be potentially O(n) also.

This is not very efficient. If we were to create our priority queue in this manner the run time for both operations would not be very good. If we then base a sort on such a data structure, its run time would be no better than one of the simple sorts. Thus, clearly this isn't how we should implement a priority queue.

The interesting thing about a priority queue is that we really don't care where any value other than the one with the highest priority is. We care about where the highest priority item is and we want to be able to find it and remove it quickly but all other values can be essentially anywhere.

A binary heap is a data structure that can help us achieve this.

## Binary Heap - Basic Definitions

Before we begin with the definitions below, and since they involve trees, it may be a good idea to look at the tree definitions first so that the definitions with respect to heaps make more sense.

See: [Tree Definitions](/H-Trees/intro-to-trees)

**Binary Heap** - A binary heap is a **complete binary tree** where the **heap order property** is always maintained.

**Binary Tree** - A binary tree is either a) empty (no nodes), or b) contains a root node with two children which are both binary trees.

**Complete Binary Tree** - A binary tree where there are no missing nodes in all except at the bottom level. At the bottom level the missing nodes must be to the right of all other nodes

These binary trees are complete.

![Complete Binary Trees](./images/inline-2d49851708.png)

These binary trees are not complete. The first one is missing a node one level higher than leaves, the second is missing further left in the tree than an existing node

![Not Complete Binary Trees](./images/inline-cee2ea81df.png)

**Heap Order Property**: For each node, the parent of the node must have a higher priority, while its children must have a lower priority. There is no ordering of priority other than this rule. Thus, the highest priority item will be at the root of the tree. Below is a heap where we define the smaller value as having higher priority:

![Heap Order Property: parent has higher priority than children](./images/inline-d52ee3b41b.png)

## Insertion

Insertion into a heap must maintain both the complete binary tree structure and the heap order property. To do this what we do is the following.

- create a new empty node in the left most open spot at the bottom level of the tree
- If value can be placed into node without violating heap order property put it in
- otherwise pull the value from parent into the empty node
- repeat the previous two steps until the value can be placed

This process effectively creates an empty node starting at the bottom of the tree. The empty node moves up until it is in the correct position and the value can be placed inside the empty node. This process of moving the empty node towards the root is called ***percolate up***

### Example

Create a min heap (meanning that a node with a smaller value has more priority over another node with a larger value) by inserting these number in the order given: 10, 6, 20, 5, 16, 17, 13, 2

#### Insert 10 :

![](./images/inline-972eba1936.png)

#### Insert 6:

![](./images/inline-5f2031cb95.png)

#### Insert 20:

![](./images/inline-c363701b52.png)

#### Insert 5

![](./images/heapinsert4.png)

#### Insert 16

![](./images/inline-bbca38e5f9.png)

#### Insert 17

![](./images/heapinsertion6.png)

#### Insert 13

![](./images/heapinsertion7.png)

#### Insert 2

![](./images/heapinsertion8.png)

## Removal

The highest priority value is always the value that is removed from the binary heap. The way that the Heap is set up, the node with the highest priority is at the root. Finding it is easy but the removal process must ensure that both the complete binary tree structure along with the heap order property is maintained. Therefore, just removing the root would be a bad idea.

In order for the complete binary tree property to be maintained we will be removing the right most node at the bottom level. Note that a complete binary tree with n nodes can only have 1 shape, so the shape is pretty much determined by the fact that removing a value creates a tree with one fewer node.

The empty spot that had been created by the removal of the value at root must be filled and the value that had been in the rightmost node must go back into the heap. We can accomplish this by doing the following:

- If the value could be placed into the empty node (remember, this starts at root) without violating the Heap Order Property, put it in and we are done
- otherwise move the child with the higher priority up (the empty spot moves down).
- Repeat until value is placed

The process of moving the empty spot down the heap is called ***percolate down***

### Example: (Note, removal always removes value from root)

![](./images/heapdeletion.png)

## Implementation

Clearly we want to implement the heap in as simple a manner as possible. Although we can use a link structure to represent each node and their children, this structure is actually not that good for a heap. One reason is that each node needs two extra references (to its children) so for small data the memory needed for the references could easily exceed that of the data. In Python this is even more pronounced: every node is a separate object with its own bookkeeping overhead (typically several dozen bytes in CPython), while each slot of a Python list is a single reference (8 bytes on a 64-bit machine). Also, we really don't need the linking structure because our tree is a complete binary tree. This makes it very easy for us to use an array to represent our tree.

Idea is this. Store the data in successive array elements. Use the index values to find the child and parent of any node.

Suppose data was stored in element i. The left child of that node is in element 2i+1 The right child of the node is in element 2i+2 The parent of the node is stored in (i-1)/2 (for all but root node which has no parent)

![The heap on the left can be stored in an array](./images/heaprepresentation.png)

This representation is very convenient because when we add values to the end of the array it is like we are adding a node to the leftmost available spot at the bottom level.

We do not have empty elements in the array/list simply because of the definition of the heap (that it is a complete binary tree)

We also eliminate any need for child/parent references or the overhead of creating node objects as we go.

:::note
These notes use **0-based** indexing: the root is at index 0. In Python, the parent formula must use integer (floor) division, `(i - 1) // 2`, because `(i - 1) / 2` produces a `float`, which cannot be used as a list index. Some other textbooks store the root at index 1 instead; then the formulas become $2i$, $2i+1$ and $\lfloor i/2 \rfloor$. Python's `heapq` module uses the same 0-based layout as these notes.
:::

## Python Implementation

:::info Added for the Python edition
This section gives a complete, tested array-based binary heap that follows the algorithms described above.
:::

The class below stores the heap in a Python list and uses exactly the index formulas from the notes. A single class handles both kinds of heap: it is given a function `higher_priority(a, b)` that returns `True` when `a` should be closer to the root than `b`. A `MinHeap` uses `<` (smaller value means higher priority) and a `MaxHeap` uses `>`.

Insertion and removal are written exactly the way they are described above: an *empty spot* (`hole`) moves up or down the tree, values are pulled into it, and the value being placed is written only once, when its final position has been found. This does fewer assignments than swapping the value at every step.

```python
from __future__ import annotations

import operator
from typing import Any, Callable, Iterable


class BinaryHeap:
    """A binary heap whose ordering is given by ``higher_priority(a, b)``.

    ``higher_priority(a, b)`` must return True when ``a`` should be closer to
    the root than ``b``.
    """

    def __init__(self, higher_priority: Callable[[Any, Any], bool],
                 items: Iterable[Any] = ()) -> None:
        self._higher = higher_priority
        self._data: list[Any] = list(items)
        # turn an arbitrary list into a heap in O(n) (see the Heap Sort page)
        for i in range((len(self._data) - 2) // 2, -1, -1):
            self._percolate_down(i)

    # ----- index formulas (0-based) -----
    @staticmethod
    def _left(i: int) -> int:
        return 2 * i + 1

    @staticmethod
    def _right(i: int) -> int:
        return 2 * i + 2

    @staticmethod
    def _parent(i: int) -> int:
        return (i - 1) // 2

    # ----- public interface -----
    def insert(self, value: Any) -> None:
        """Add ``value`` to the heap. O(log n)."""
        # create a new empty node in the leftmost open spot of the bottom level
        self._data.append(value)
        hole = len(self._data) - 1
        # percolate up: while value can't go into the hole, pull the parent down
        while hole > 0:
            parent = self._parent(hole)
            if self._higher(value, self._data[parent]):
                self._data[hole] = self._data[parent]
                hole = parent
            else:
                break
        self._data[hole] = value

    def front(self) -> Any:
        """Return (without removing) the highest priority value. O(1)."""
        if not self._data:
            raise IndexError("front() on an empty heap")
        return self._data[0]

    def delete(self) -> Any:
        """Remove and return the highest priority value (the root). O(log n)."""
        if not self._data:
            raise IndexError("delete() on an empty heap")
        top = self._data[0]
        # remove the rightmost node of the bottom level, keep its value in a temp
        last = self._data.pop()
        if self._data:
            # the root is now the empty spot; percolate it down and place `last`
            self._data[0] = last
            self._percolate_down(0)
        return top

    def _percolate_down(self, hole: int) -> None:
        """Move the value at ``hole`` down until the heap order property holds."""
        n = len(self._data)
        value = self._data[hole]
        while True:
            child = self._left(hole)
            if child >= n:                       # hole is a leaf
                break
            right = self._right(hole)
            if right < n and self._higher(self._data[right], self._data[child]):
                child = right                    # pick the higher priority child
            if self._higher(self._data[child], value):
                self._data[hole] = self._data[child]   # move child up, hole down
                hole = child
            else:
                break
        self._data[hole] = value

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return not self._data

    def to_list(self) -> list[Any]:
        """A copy of the underlying array (useful for checking the layout)."""
        return list(self._data)

    def is_valid(self) -> bool:
        """True if every parent has priority >= its children."""
        return all(not self._higher(self._data[i], self._data[self._parent(i)])
                   for i in range(1, len(self._data)))

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._data})"


class MinHeap(BinaryHeap):
    """Smaller values have higher priority (the root holds the minimum)."""

    def __init__(self, items: Iterable[Any] = ()) -> None:
        super().__init__(operator.lt, items)


class MaxHeap(BinaryHeap):
    """Bigger values have higher priority (the root holds the maximum)."""

    def __init__(self, items: Iterable[Any] = ()) -> None:
        super().__init__(operator.gt, items)
```

Running the insertion example from the notes (10, 6, 20, 5, 16, 17, 13, 2) produces exactly the array shown in the last diagram, and repeatedly deleting returns the values in priority order:

```python
h = MinHeap()
for v in [10, 6, 20, 5, 16, 17, 13, 2]:
    h.insert(v)
print(h.to_list())
print([h.delete() for _ in range(len(h))])
```

Output:

```text
[2, 5, 13, 6, 16, 20, 17, 10]
[2, 5, 6, 10, 13, 16, 17, 20]
```

Similarly, starting from the heap in the removal example, `[2, 5, 13, 8, 6, 20, 17, 10]`, one call to `delete()` returns `2` and leaves `[5, 6, 13, 8, 10, 20, 17]`, matching the final diagram.

### Complexity summary

| Operation | Worst case | Why |
| --- | --- | --- |
| `insert` | $O(\log n)$ | the empty spot moves up at most one level per step, and a complete tree has about $\log_2 n$ levels |
| `front` | $O(1)$ | the highest priority value is always at index 0 |
| `delete` | $O(\log n)$ | the empty spot moves down at most one level per step |
| build from a list of $n$ values | $O(n)$ | bottom-up heapify, explained on the next page |

Appending to a Python list is amortized $O(1)$ and `list.pop()` from the end is $O(1)$, which is why adding/removing the bottom-right node is cheap.

## A Priority Queue Example

:::info Added for the Python edition
This section shows the heap being used as the hospital emergency room priority queue described at the top of the page.
:::

Each patient gets a priority number where a *lower* number is *more* urgent, so a `MinHeap` is the right choice. The heap stores tuples. Python compares tuples element by element, so the priority is compared first. The second element is an arrival counter: it breaks ties so that patients with the same priority are seen in the order they arrived, and it guarantees that the third element (the patient) never has to be compared.

```python
class PriorityQueue:
    """Emergency-room style priority queue built on MinHeap.

    A *lower* priority number means *more* urgent. Items with equal priority
    come out in arrival order (first come, first served), because each entry
    stores an increasing arrival counter as a tie breaker.
    """

    def __init__(self) -> None:
        self._heap: MinHeap = MinHeap()
        self._arrivals = 0

    def enqueue(self, item: Any, priority: int) -> None:
        self._heap.insert((priority, self._arrivals, item))
        self._arrivals += 1

    def dequeue(self) -> Any:
        priority, arrival, item = self._heap.delete()
        return item

    def peek(self) -> Any:
        return self._heap.front()[2]

    def __len__(self) -> int:
        return len(self._heap)
```

```python
er = PriorityQueue()
er.enqueue("sprained ankle", 4)
er.enqueue("heart attack", 1)
er.enqueue("broken arm", 3)
er.enqueue("stroke", 1)
er.enqueue("flu", 5)
print([er.dequeue() for _ in range(len(er))])
```

Output:

```text
['heart attack', 'stroke', 'broken arm', 'sprained ankle', 'flu']
```

## Python's `heapq` Module

:::info Added for the Python edition
This section shows the standard library's heap, which is what you would normally use in real Python programs.
:::

The `heapq` module does not define a class. Instead, its functions treat an ordinary Python `list` as a **min heap** stored with the same 0-based layout as these notes (`heap[0]` is the smallest item, the children of index `i` are at `2*i + 1` and `2*i + 2`).

| Function | What it does | Cost |
| --- | --- | --- |
| `heapq.heappush(heap, item)` | insert (percolate up) | $O(\log n)$ |
| `heapq.heappop(heap)` | remove and return the smallest item (percolate down) | $O(\log n)$ |
| `heap[0]` | look at the smallest item | $O(1)$ |
| `heapq.heapify(lst)` | turn a list into a heap in place | $O(n)$ |
| `heapq.heappushpop(heap, item)` / `heapq.heapreplace(heap, item)` | push and pop in one, faster step | $O(\log n)$ |
| `heapq.nsmallest(k, it)` / `heapq.nlargest(k, it)` | the $k$ smallest/largest items | about $O(n \log k)$ |

```python
import heapq

heap = []
for v in [10, 6, 20, 5, 16, 17, 13, 2]:
    heapq.heappush(heap, v)
print(heap)                      # [2, 5, 13, 6, 16, 20, 17, 10]  same as the notes
print(heapq.heappop(heap))       # 2
```

**Max heaps with `heapq`.** Because `heapq` is a min heap, the classic trick for a max heap is to store the *negated* values and negate them again when they come out:

```python
def max_heap_by_negation(values: list[int]) -> list[int]:
    """heapq is a min heap; store -value to make the biggest value come out first."""
    heap = [-v for v in values]
    heapq.heapify(heap)                  # O(n) bottom-up heapify
    return [-heapq.heappop(heap) for _ in range(len(heap))]
```

```python
print(max_heap_by_negation([10, 6, 20, 5, 16, 17, 13, 2]))
# [20, 17, 16, 13, 10, 6, 5, 2]
```

Negation only works for numbers. Starting with Python 3.14, `heapq` also has public max-heap functions (`heapify_max`, `heappush_max`, `heappop_max`, `heapreplace_max`, `heappushpop_max`) that work for any comparable values.

**Priority queues with `heapq`.** Store `(priority, count, task)` tuples. The unique, increasing `count` (from `itertools.count()`) breaks ties so that equal-priority tasks come out first-in first-out and the tasks themselves are never compared:

```python
import heapq
import itertools


class TaskQueue:
    """Priority queue of tasks; lower number = higher priority, ties are FIFO.

    Entries are ``(priority, count, task)`` tuples. The unique, increasing
    ``count`` breaks ties so the tasks themselves are never compared (they
    might not even be comparable).
    """

    def __init__(self) -> None:
        self._heap: list[tuple[int, int, str]] = []
        self._counter = itertools.count()

    def push(self, task: str, priority: int) -> None:
        heapq.heappush(self._heap, (priority, next(self._counter), task))

    def pop(self) -> str:
        if not self._heap:
            raise IndexError("pop from an empty TaskQueue")
        return heapq.heappop(self._heap)[2]

    def __len__(self) -> int:
        return len(self._heap)
```

:::tip
The standard library also has `queue.PriorityQueue`. It is built on `heapq` but adds locking so that several threads can share it safely, which makes it slower. For single-threaded code, use `heapq` directly.
:::

The complete, tested code for this page is in `code/I-Heaps/binary_heap.py` and `code/I-Heaps/heapq_examples.py`.

## Practice Questions

:::info Added for the Python edition
These questions let you check your understanding of binary heaps.
:::

1. Insert 15, 3, 9, 1, 12, 7 (in that order) into an empty min heap. Draw the tree and write the array after each insertion.
2. Starting from the min heap `[2, 5, 13, 6, 16, 20, 17, 10]`, call `delete()` twice. What does the array look like afterwards?
3. In a heap stored in a list of length $n$, which indexes hold leaf nodes?
4. Why does a binary heap never have "holes" (unused elements) in its list, while storing an arbitrary binary tree in a list in the same way can?
5. Add a method `change_priority(index, new_value)` to `BinaryHeap`. When does it need to percolate up, and when down?
6. Use `heapq.heappushpop` to keep track of the 3 largest values seen in a stream of numbers using a heap of size 3.

:::tip Answers to questions 2 and 3

2. After the first delete: `[5, 6, 13, 10, 16, 20, 17]`. After the second delete: `[6, 10, 13, 17, 16, 20]`.
3. The leaves are at indexes $\lfloor n/2 \rfloor$ through $n - 1$. Every index from 0 to $\lfloor (n-2)/2 \rfloor$ has at least one child.

:::
