"""Merge sort.

Accompanies the "Merge Sort" page. ``merge_sort``, ``recursive_merge_sort`` and
``merge`` are the functions from the original notes (with type hints added).
``merge_sorted_lists`` and ``merge_sort_simple`` were added for the Python
edition to show a shorter (but more memory hungry) version.
"""

import heapq
import random
import sys


def merge_sort(mylist: list) -> None:
    empty_list = [0] * len(mylist)  # create an empty list for merging.  doing it once
                                    # is more efficient than repeatedly creating it when merging

    recursive_merge_sort(mylist, 0, len(mylist) - 1, empty_list)  # call recursive mergesort


def recursive_merge_sort(mylist: list, first_index: int, last_index: int, empty_list: list) -> None:
    # recursive merge sort.  the base case occurs when first_index >= last_index
    # that situation will only occur if the portion of the list is size 0 or 1.
    # in either case, do nothing and exit function.

    if first_index < last_index:
        mid_index = (first_index + last_index) // 2
        recursive_merge_sort(mylist, first_index, mid_index, empty_list)
        recursive_merge_sort(mylist, mid_index + 1, last_index, empty_list)
        merge(mylist, first_index, mid_index + 1, last_index, empty_list)


# this function will merge two sorted pieces of an array into a single sorted segment.
# We will refer to the two smaller sorted pieces of lists as a and b.
# These are not true lists but rather pieces of mylist
# list a starts at a_first_index and ends at b_first_index - 1 (inclusive)
# list b starts at b_first_index and ends at b_last_index (inclusive)
# this function will merge them together using empty_list as temporary storage
# once it is merged together, it is copied back into mylist, creating a single
# sorted segment that starts at a_first_index to b_last_index (inclusive)

def merge(mylist: list, a_first_index: int, b_first_index: int, b_last_index: int, empty_list: list) -> None:
    a_ptr = a_first_index  # used to track value from a
    b_ptr = b_first_index
    empty_list_index = a_ptr

    while (a_ptr < b_first_index) and (b_ptr <= b_last_index):
        if mylist[a_ptr] <= mylist[b_ptr]:
            empty_list[empty_list_index] = mylist[a_ptr]
            empty_list_index += 1
            a_ptr += 1
        else:
            empty_list[empty_list_index] = mylist[b_ptr]
            empty_list_index += 1
            b_ptr += 1

    while a_ptr < b_first_index:
        empty_list[empty_list_index] = mylist[a_ptr]
        empty_list_index += 1
        a_ptr += 1

    while b_ptr <= b_last_index:
        empty_list[empty_list_index] = mylist[b_ptr]
        empty_list_index += 1
        b_ptr += 1

    for i in range(a_first_index, b_last_index + 1):
        mylist[i] = empty_list[i]


def merge_sorted_lists(a: list, b: list) -> list:
    """Merge two already sorted lists into a new sorted list in O(len(a) + len(b))."""
    merged = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:          # <= takes from a first on ties, keeping the sort stable
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])          # at most one of these two still has values left
    merged.extend(b[j:])
    return merged


def merge_sort_simple(values: list) -> list:
    """Return a new sorted list. Short and clear, but slicing copies the data."""
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort_simple(values[:mid])
    right = merge_sort_simple(values[mid:])
    return merge_sorted_lists(left, right)


class Item:
    """Compares by key only, so we can test stability."""

    def __init__(self, key: int, tag: int) -> None:
        self.key = key
        self.tag = tag

    def __le__(self, other: "Item") -> bool:
        return self.key <= other.key

    def __lt__(self, other: "Item") -> bool:
        return self.key < other.key


if __name__ == "__main__":
    example = [38, 27, 43, 3, 9, 82, 10]
    merge_sort(example)
    print(example)                                        # [3, 9, 10, 27, 38, 43, 82]
    print(merge_sorted_lists([1, 4, 9], [2, 3, 10, 11]))  # [1, 2, 3, 4, 9, 10, 11]

    rng = random.Random(7)
    test_cases = [
        [],
        [1],
        [2, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 3, 3, 3],
        [4, -1, 0, -7, 4, 2],
        [rng.randint(-1000, 1000) for _ in range(1001)],
        ["pear", "apple", "fig", "banana"],
    ]
    for case in test_cases:
        data = list(case)
        merge_sort(data)
        assert data == sorted(case), case
        copy = list(case)
        assert merge_sort_simple(case) == sorted(case), case
        assert case == copy                     # merge_sort_simple does not modify its input

    assert merge_sorted_lists([], []) == []
    assert merge_sorted_lists([], [1, 2]) == [1, 2]
    assert merge_sorted_lists([1, 2], []) == [1, 2]
    a = sorted(rng.randint(0, 50) for _ in range(40))
    b = sorted(rng.randint(0, 50) for _ in range(25))
    assert merge_sorted_lists(a, b) == sorted(a + b) == list(heapq.merge(a, b))

    # merge sort is stable: equal keys keep their original order
    items = [Item(rng.randint(0, 5), tag) for tag in range(200)]
    merge_sort(items)
    assert all(
        (x.key, x.tag) <= (y.key, y.tag) for x, y in zip(items, items[1:])
    )
    simple = merge_sort_simple([Item(k, t) for t, k in enumerate([3, 1, 3, 1, 2])])
    assert [(x.key, x.tag) for x in simple] == [(1, 1), (1, 3), (2, 4), (3, 0), (3, 2)]

    # recursion depth is only about log2(n), so large lists are fine
    big = [rng.random() for _ in range(100_000)]
    expected = sorted(big)
    merge_sort(big)
    assert big == expected
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(100)              # depth needed is only ~17 + a few test frames
    try:
        big = [rng.random() for _ in range(100_000)]
        merge_sort(big)
        assert big == sorted(big)
    finally:
        sys.setrecursionlimit(old_limit)

    print("All merge sort tests passed.")
