"""Heap sort, as described in the "Heapify and Heap Sort" notes.

1. Build a max heap in place with heapify(), starting at the last non-leaf
   node, index (n - 2) // 2, and working back to the root.
2. Repeatedly swap the root (the largest value) with the last value of the
   heap, shrink the heap by one, and heapify() the root again.

The result is sorted in ascending order using O(1) extra space.
"""

from __future__ import annotations

from typing import Any

from binary_heap import MinHeap


def heap_sort_with_heap_object(mylist: list[Any]) -> None:
    """The simple but not good version: uses a separate heap (O(n) extra space)."""
    the_heap = MinHeap()
    size = len(mylist)
    for i in range(0, size):
        the_heap.insert(mylist[i])

    for i in range(0, size):
        mylist[i] = the_heap.front()
        the_heap.delete()


def heapify(mylist: list[Any], i: int, n: int) -> None:
    """Make the subtree rooted at index ``i`` a max heap.

    Only the first ``n`` elements of ``mylist`` belong to the heap. Both
    subtrees of ``i`` must already be max heaps.
    """
    left = 2 * i + 1
    right = 2 * i + 2
    largest = i
    if left < n and mylist[left] > mylist[largest]:
        largest = left
    if right < n and mylist[right] > mylist[largest]:
        largest = right
    if largest != i:
        # swap current node with the higher priority child, then fix that subtree
        mylist[i], mylist[largest] = mylist[largest], mylist[i]
        heapify(mylist, largest, n)


def build_max_heap(mylist: list[Any]) -> None:
    """Turn ``mylist`` into a max heap in place, in O(n) time."""
    n = len(mylist)
    # leaves are already heaps; start at the first non-leaf node from the bottom
    for i in range((n - 2) // 2, -1, -1):
        heapify(mylist, i, n)


def heap_sort(mylist: list[Any]) -> None:
    """Sort ``mylist`` in ascending order, in place. O(n log n), not stable."""
    build_max_heap(mylist)
    for end in range(len(mylist) - 1, 0, -1):
        # the root holds the largest value: move it to the open spot at the back
        mylist[0], mylist[end] = mylist[end], mylist[0]
        # the heap is now one element smaller; restore heap order from the root
        heapify(mylist, 0, end)


if __name__ == "__main__":
    import random

    # heapify example from the notes
    example = [1, 6, 3, 5, 8, 4, 7, 2]
    calls: list[int] = []
    original_heapify = heapify

    def traced_heapify(mylist: list[Any], i: int, n: int) -> None:
        calls.append(i)
        original_heapify(mylist, i, n)

    # recursive calls look up the global name, so they are traced too
    heapify = traced_heapify
    build_max_heap(example)
    heapify = original_heapify
    assert example == [8, 6, 7, 5, 1, 4, 3, 2]
    # heapify(3), heapify(2), heapify(1), heapify(0) and the recursive heapify(1)/(4)
    assert calls[:4] == [3, 2, 6, 1]          # heapify(2) recursed into index 6
    assert calls[4:] == [4, 0, 1, 4]          # heapify(1) -> 4, heapify(0) -> 1 -> 4

    data = [1, 6, 3, 5, 8, 4, 7, 2]
    heap_sort(data)
    assert data == [1, 2, 3, 4, 5, 6, 7, 8]

    simple = [1, 6, 3, 5, 8, 4, 7, 2]
    heap_sort_with_heap_object(simple)
    assert simple == sorted(simple)

    # edge cases
    for case in ([], [5], [2, 1], [1, 2], [3, 3, 3], [5, 4, 3, 2, 1], [-1, 0, -5, 9, 0]):
        a, b = list(case), list(case)
        heap_sort(a)
        heap_sort_with_heap_object(b)
        assert a == b == sorted(case), case

    words = ["pear", "apple", "fig", "banana"]
    heap_sort(words)
    assert words == ["apple", "banana", "fig", "pear"]

    rng = random.Random(7)
    for _ in range(300):
        values = [rng.randint(-100, 100) for _ in range(rng.randint(0, 60))]
        expected = sorted(values)
        heap_sort(values)
        assert values == expected

    print("heapified:", [8, 6, 7, 5, 1, 4, 3, 2])
    print("sorted:   ", data)
    print("All heap_sort tests passed.")
