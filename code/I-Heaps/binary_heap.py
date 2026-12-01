"""Array (Python list) based binary heap, following the notes exactly.

The heap is stored with 0-based indexing:

* left child of index i  -> 2*i + 1
* right child of index i -> 2*i + 2
* parent of index i      -> (i - 1) // 2   (the root, index 0, has no parent)

Insertion uses *percolate up* and removal uses *percolate down*. Both are
written the way the notes describe them: an "empty node" (a hole) moves
through the tree and values are pulled into it, and the value being placed
is written only once, when its final position is known.
"""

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


if __name__ == "__main__":
    import random

    # index formulas from the notes
    assert BinaryHeap._left(0) == 1 and BinaryHeap._right(0) == 2
    assert BinaryHeap._left(3) == 7 and BinaryHeap._right(3) == 8
    assert BinaryHeap._parent(7) == 3 and BinaryHeap._parent(8) == 3
    assert BinaryHeap._parent(1) == 0 and BinaryHeap._parent(2) == 0

    # insertion example from the notes: 10, 6, 20, 5, 16, 17, 13, 2
    h: MinHeap = MinHeap()
    snapshots = []
    for v in [10, 6, 20, 5, 16, 17, 13, 2]:
        h.insert(v)
        assert h.is_valid()
        snapshots.append(h.to_list())
    assert snapshots[1] == [6, 10]
    assert snapshots[3] == [5, 6, 20, 10]
    assert snapshots[6] == [5, 6, 13, 10, 16, 20, 17]
    assert h.to_list() == [2, 5, 13, 6, 16, 20, 17, 10]
    assert h.front() == 2 and len(h) == 8

    # removal example from the notes (that diagram starts from this heap)
    d: MinHeap = MinHeap()
    d._data = [2, 5, 13, 8, 6, 20, 17, 10]
    assert d.is_valid()
    assert d.delete() == 2
    assert d.to_list() == [5, 6, 13, 8, 10, 20, 17]

    # removing everything gives the values in priority order
    assert [h.delete() for _ in range(len(h))] == [2, 5, 6, 10, 13, 16, 17, 20]
    assert h.is_empty()

    # empty heap errors
    for op in (h.front, h.delete):
        try:
            op()
        except IndexError:
            pass
        else:
            raise AssertionError("expected IndexError")

    # max heap, duplicates, single element, building from an existing list
    mx = MaxHeap([1, 6, 3, 5, 8, 4, 7, 2])
    assert mx.to_list() == [8, 6, 7, 5, 1, 4, 3, 2]     # heapify example
    assert [mx.delete() for _ in range(8)] == [8, 7, 6, 5, 4, 3, 2, 1]
    dup = MinHeap([3, 1, 3, 1, 2])
    assert [dup.delete() for _ in range(5)] == [1, 1, 2, 3, 3]
    one = MaxHeap([42])
    assert one.front() == 42 and one.delete() == 42 and len(one) == 0

    # randomized comparison against sorted()
    rng = random.Random(2026)
    for _ in range(200):
        values = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        mn = MinHeap()
        for v in values:
            mn.insert(v)
            assert mn.is_valid()
        out = []
        while not mn.is_empty():
            out.append(mn.delete())
            assert mn.is_valid()
        assert out == sorted(values)
        built = MaxHeap(values)
        assert built.is_valid()
        assert [built.delete() for _ in range(len(values))] == sorted(values, reverse=True)

    # priority queue example (lower number = more urgent)
    er: PriorityQueue = PriorityQueue()
    er.enqueue("sprained ankle", 4)
    er.enqueue("heart attack", 1)
    er.enqueue("broken arm", 3)
    er.enqueue("stroke", 1)
    er.enqueue("flu", 5)
    assert er.peek() == "heart attack"
    order = [er.dequeue() for _ in range(len(er))]
    assert order == ["heart attack", "stroke", "broken arm", "sprained ankle", "flu"]
    print("ER order:", order)

    print("All binary_heap tests passed.")
