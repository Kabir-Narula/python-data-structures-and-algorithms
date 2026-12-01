"""Using Python's built-in ``heapq`` module as a priority queue.

``heapq`` works on an ordinary list and keeps it as a 0-based *min* heap:
``heap[0]`` is always the smallest item, and the children of index ``i`` are
at ``2*i + 1`` and ``2*i + 2`` - the same layout as in the notes.
"""

from __future__ import annotations

import heapq
import itertools


def min_heap_demo(values: list[int]) -> list[int]:
    """Push every value, then pop them all: smallest comes out first."""
    heap: list[int] = []
    for v in values:
        heapq.heappush(heap, v)          # percolate up, O(log n)
    return [heapq.heappop(heap) for _ in range(len(heap))]   # percolate down


def max_heap_by_negation(values: list[int]) -> list[int]:
    """heapq is a min heap; store -value to make the biggest value come out first."""
    heap = [-v for v in values]
    heapq.heapify(heap)                  # O(n) bottom-up heapify
    return [-heapq.heappop(heap) for _ in range(len(heap))]


def max_heap_py314(values: list[int]) -> list[int]:
    """Python 3.14+ has public max-heap functions (heapify_max, heappop_max, ...)."""
    heap = list(values)
    heapq.heapify_max(heap)
    return [heapq.heappop_max(heap) for _ in range(len(heap))]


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


if __name__ == "__main__":
    data = [10, 6, 20, 5, 16, 17, 13, 2]

    heap: list[int] = []
    for v in data:
        heapq.heappush(heap, v)
    # same array layout as the insertion example in the notes
    assert heap == [2, 5, 13, 6, 16, 20, 17, 10]

    assert min_heap_demo(data) == sorted(data)
    assert max_heap_by_negation(data) == sorted(data, reverse=True)
    if hasattr(heapq, "heappop_max"):
        assert max_heap_py314(data) == sorted(data, reverse=True)

    assert heapq.nsmallest(3, data) == [2, 5, 6]
    assert heapq.nlargest(2, data) == [20, 17]
    assert min_heap_demo([]) == [] and max_heap_by_negation([]) == []

    tq = TaskQueue()
    tq.push("write report", 3)
    tq.push("fix production bug", 1)
    tq.push("reply to email", 3)
    tq.push("lunch", 2)
    order = [tq.pop() for _ in range(len(tq))]
    assert order == ["fix production bug", "lunch", "write report", "reply to email"]
    try:
        tq.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("expected IndexError")

    print("min order:", min_heap_demo(data))
    print("max order:", max_heap_by_negation(data))
    print("tasks:", order)
    print("All heapq_examples tests passed.")
