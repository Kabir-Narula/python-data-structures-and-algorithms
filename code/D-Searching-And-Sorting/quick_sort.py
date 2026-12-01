"""Quick sort.

Accompanies the "Quick Sort" page. ``quick_sort``, ``recursive_quick_sort``,
``insertion_sort`` and ``partition`` are the functions from the original notes
(with type hints added, and with THRESHOLD now passed along in the recursive
calls so that a custom threshold is actually used).

``quick_sort_3way`` and its helpers were added for the Python edition. They fix
two weaknesses of the original version in Python:
- with many equal values, ``partition`` puts all of them on one side, so the
  recursion goes about n levels deep and raises RecursionError (and takes
  O(n^2) time);
- even with distinct values, an unlucky run of pivots could make the recursion
  deep. Recursing only into the smaller piece keeps the depth O(log n).
"""

import random
import sys


def quick_sort(mylist: list) -> None:
    recursive_quick_sort(mylist, 0, len(mylist) - 1)  # call recursive quicksort


def recursive_quick_sort(mylist: list, left: int, right: int, THRESHOLD: int = 32) -> None:
    if right - left <= THRESHOLD:
        insertion_sort(mylist, left, right)
    else:
        pivot_position = partition(mylist, left, right)
        recursive_quick_sort(mylist, left, pivot_position - 1, THRESHOLD)
        recursive_quick_sort(mylist, pivot_position + 1, right, THRESHOLD)


def insertion_sort(mylist: list, left: int, right: int) -> None:
    for i in range(left + 1, right + 1):
        curr = mylist[i]  # store the first number in the unsorted part of
                          # of array into curr
        j = i
        # this loop shifts value within sorted part of array to open a spot for curr
        while j > left and mylist[j - 1] > curr:
            mylist[j] = mylist[j - 1]
            j = j - 1
        mylist[j] = curr


def partition(mylist: list, left: int, right: int) -> int:
    # choose a random index between left and right inclusive
    pivot_location = random.randint(left, right)

    # get the pivot
    pivot = mylist[pivot_location]

    # move the pivot out of the way by swapping with
    # last value of partition.  This step is crucial as pivot will
    # end up "moving" if we don't get it out of the way which will
    # lead to inconsistent results.
    mylist[pivot_location] = mylist[right]
    mylist[right] = pivot

    end_of_smaller = left - 1

    # note the loop below does not look at pivot which is in mylist[right]
    for j in range(left, right):
        if mylist[j] <= pivot:
            end_of_smaller += 1
            mylist[end_of_smaller], mylist[j] = mylist[j], mylist[end_of_smaller]

    # restore the pivot
    mylist[end_of_smaller + 1], mylist[right] = mylist[right], mylist[end_of_smaller + 1]

    # and return its location
    return end_of_smaller + 1


def partition_3way(mylist: list, left: int, right: int) -> tuple[int, int]:
    """Partition mylist[left..right] around a random pivot into three groups.

    Afterwards:
        mylist[left .. lt-1]   < pivot
        mylist[lt .. gt]      == pivot
        mylist[gt+1 .. right]  > pivot
    and (lt, gt) is returned.
    """
    pivot = mylist[random.randint(left, right)]
    lt = left        # next position for a value smaller than the pivot
    i = left         # current value being examined
    gt = right       # next position (from the right) for a value bigger than the pivot
    while i <= gt:
        if mylist[i] < pivot:
            mylist[lt], mylist[i] = mylist[i], mylist[lt]
            lt += 1
            i += 1
        elif mylist[i] > pivot:
            mylist[i], mylist[gt] = mylist[gt], mylist[i]
            gt -= 1  # don't advance i: the value swapped in hasn't been examined yet
        else:
            i += 1
    return lt, gt


def recursive_quick_sort_3way(mylist: list, left: int, right: int, threshold: int = 32) -> None:
    """Sort mylist[left..right] in place using three-way quick sort."""
    while right - left > threshold:
        lt, gt = partition_3way(mylist, left, right)
        # values equal to the pivot (lt..gt) are already in their final place.
        # recurse into the smaller piece and loop on the larger one, so the
        # recursion depth is at most about log2(n)
        if lt - left < right - gt:
            recursive_quick_sort_3way(mylist, left, lt - 1, threshold)
            left = gt + 1
        else:
            recursive_quick_sort_3way(mylist, gt + 1, right, threshold)
            right = lt - 1
    insertion_sort(mylist, left, right)


def quick_sort_3way(mylist: list) -> None:
    """Sort mylist in place. Handles duplicates well; recursion depth O(log n)."""
    recursive_quick_sort_3way(mylist, 0, len(mylist) - 1)


if __name__ == "__main__":
    example = [9, 4, 7, 1, 8, 2, 2, 6]
    quick_sort(example)
    print(example)                     # [1, 2, 2, 4, 6, 7, 8, 9]

    rng = random.Random(42)
    random.seed(1)
    test_cases = [
        [],
        [1],
        [2, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 3, 3, 3],
        [4, -1, 0, -7, 4, 2],
        list(range(500)),                                  # sorted, bigger than THRESHOLD
        list(range(500, 0, -1)),                           # reverse sorted
        [rng.randint(-1000, 1000) for _ in range(2000)],
        [rng.randint(0, 3) for _ in range(800)],           # lots of duplicates
        ["pear", "apple", "fig", "banana"] * 20,
    ]
    for sort in (quick_sort, quick_sort_3way):
        for case in test_cases:
            data = list(case)
            sort(data)
            assert data == sorted(case), (sort.__name__, case[:10])

    # a custom threshold is passed down through the recursion
    for threshold in (0, 1, 5, 100):
        data = [rng.randint(0, 100) for _ in range(300)]
        expected = sorted(data)
        recursive_quick_sort(data, 0, len(data) - 1, threshold)
        assert data == expected
        data = [rng.randint(0, 100) for _ in range(300)]
        expected = sorted(data)
        recursive_quick_sort_3way(data, 0, len(data) - 1, threshold)
        assert data == expected

    # partition places the pivot correctly
    for _ in range(200):
        data = [rng.randint(0, 20) for _ in range(rng.randint(1, 40))]
        p = partition(data, 0, len(data) - 1)
        assert all(x <= data[p] for x in data[:p])
        assert all(x > data[p] for x in data[p + 1:])
        lt, gt = partition_3way(data, 0, len(data) - 1)
        pivot = data[lt]
        assert all(x < pivot for x in data[:lt])
        assert all(x == pivot for x in data[lt:gt + 1])
        assert all(x > pivot for x in data[gt + 1:])

    # the partition trace shown on the page (random pivot index forced to 7)
    real_randint = random.randint
    random.randint = lambda a, b: 7
    try:
        traced = [9, 4, 7, 1, 8, 2, 2, 6]
        assert partition(traced, 0, 7) == 4
        assert traced == [4, 1, 2, 2, 6, 7, 9, 8]
    finally:
        random.randint = real_randint

    # the original version recurses about n levels deep on equal values
    equal_values = [7] * 3000
    try:
        quick_sort(equal_values)
    except RecursionError:
        pass
    else:
        raise AssertionError("expected RecursionError for many equal values")

    # the three-way version handles them in a single partition
    equal_values = [7] * 100_000
    quick_sort_3way(equal_values)
    assert equal_values == [7] * 100_000

    # and its recursion depth stays small even for big inputs
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(100)
    try:
        big = [rng.random() for _ in range(200_000)]
        expected = sorted(big)
        quick_sort_3way(big)
        assert big == expected
    finally:
        sys.setrecursionlimit(old_limit)

    print("All quick sort tests passed.")
