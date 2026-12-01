"""Linear search, binary search, and Python's bisect module.

Accompanies the "Searching" page. ``linear_search`` and ``binary_search`` are
the functions from the original notes (with type hints added); the rest was
added for the Python edition.
"""

from bisect import bisect_left, bisect_right, insort


def linear_search(my_list: list, key) -> int:
    for i in range(0, len(my_list)):
        if my_list[i] == key:
            return i

    return -1


def binary_search(my_list: list, key) -> int:
    low_index = 0                   # low_index stores lowest index where you might find key
    high_index = len(my_list) - 1   # high_index stores highest index where you might find key
                                    # initially these indexes cover every element in array

    while low_index <= high_index:  # when low_index become bigger than high index, we stop
                                    # because we have eliminated all possiblities
        mid_index = (low_index + high_index) // 2  # be careful here, we need to find mid point
                                                   # this is NOT high_index/2.  That only works
                                                   # when low_index == 0
        if key == my_list[mid_index]:
            return mid_index
        elif key < my_list[mid_index]:
            high_index = mid_index - 1
        else:
            low_index = mid_index + 1

    return -1


def binary_search_recursive(my_list: list, key,
                            low_index: int = 0, high_index: int | None = None) -> int:
    """Recursive binary search: return an index of key in sorted my_list, or -1.

    Base cases: the range is empty (not found) or the middle element is the key.
    Recursive case: search the half of the range where the key could still be.
    """
    if high_index is None:
        high_index = len(my_list) - 1
    if low_index > high_index:
        return -1
    mid_index = (low_index + high_index) // 2
    if key == my_list[mid_index]:
        return mid_index
    elif key < my_list[mid_index]:
        return binary_search_recursive(my_list, key, low_index, mid_index - 1)
    else:
        return binary_search_recursive(my_list, key, mid_index + 1, high_index)


def binary_search_bisect(my_list: list, key) -> int:
    """Return the index of the first occurrence of key in sorted my_list, or -1."""
    i = bisect_left(my_list, key)
    if i < len(my_list) and my_list[i] == key:
        return i
    return -1


def count_in_range(my_list: list, low, high) -> int:
    """Return how many values v in sorted my_list satisfy low <= v <= high."""
    return bisect_right(my_list, high) - bisect_left(my_list, low)


if __name__ == "__main__":
    data = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    print(linear_search(data, 13))             # 5
    print(binary_search(data, 13))             # 5
    print(binary_search(data, 4))              # -1

    unsorted = [8, 3, 5, 3, 1]
    assert linear_search(unsorted, 3) == 1     # first occurrence
    assert linear_search(unsorted, 8) == 0
    assert linear_search(unsorted, 1) == 4
    assert linear_search(unsorted, 42) == -1
    assert linear_search([], 1) == -1

    searches = [binary_search, binary_search_recursive, binary_search_bisect]
    for search in searches:
        assert search([], 5) == -1
        assert search([5], 5) == 0
        assert search([5], 4) == -1
        assert search([5], 6) == -1
        for i, value in enumerate(data):
            assert search(data, value) == i
        for missing in [0, 1, 4, 6, 12, 24, 30, 100]:
            assert search(data, missing) == -1
        words = ["apple", "banana", "cherry", "grape"]
        assert search(words, "cherry") == 2
        assert search(words, "kiwi") == -1

    # with duplicates, binary_search finds *an* index of the key;
    # the bisect version always finds the first one
    dups = [1, 2, 2, 2, 2, 3]
    assert dups[binary_search(dups, 2)] == 2
    assert binary_search_bisect(dups, 2) == 1

    # bisect basics
    assert bisect_left(dups, 2) == 1
    assert bisect_right(dups, 2) == 5
    assert bisect_left(dups, 0) == 0
    assert bisect_left(dups, 9) == len(dups)
    assert count_in_range(data, 5, 20) == 6     # 5, 7, 11, 13, 17, 19
    assert count_in_range(data, 30, 40) == 0
    assert count_in_range([], 1, 2) == 0

    # built-in linear searches
    assert (3 in unsorted) is True
    assert (42 in unsorted) is False
    assert unsorted.index(3) == 1
    assert unsorted.count(3) == 2
    try:
        unsorted.index(42)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")

    # insort keeps a list sorted as values are added
    scores = [50, 70, 90]
    insort(scores, 85)
    assert scores == [50, 70, 85, 90]
    insort(scores, 10)
    assert scores == [10, 50, 70, 85, 90]

    # Python ints never overflow, so (low + high) // 2 is always safe here
    huge = range(0, 10 ** 18, 7)               # a range supports indexing like a list
    assert binary_search(huge, 7 * 123456789) == 123456789  # type: ignore[arg-type]

    print("All searching tests passed.")
