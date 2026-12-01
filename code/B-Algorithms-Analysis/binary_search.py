"""Binary search, as analysed in "Example 2: Analysis of Binary Search".

Includes:

* ``binary_search`` - the version from the notes.
* ``binary_search_op_count`` - an instrumented copy that counts operations
  using the notes' rules and also reports how many times the loop ran.
* ``binary_search_bisect`` - the same search built on the standard
  library's ``bisect`` module.
"""

from bisect import bisect_left
from collections.abc import Sequence
from typing import Any


def binary_search(my_list: Sequence[Any], key: Any) -> int:
    """Return an index of key in the sorted sequence my_list, or -1."""
    rc = -1
    low = 0
    high = len(my_list) - 1

    while rc == -1 and low <= high:
        mid = (low + high) // 2
        if key < my_list[mid]:
            high = mid - 1
        elif key > my_list[mid]:
            low = mid + 1
        else:
            rc = mid

    return rc


def binary_search_op_count(my_list: Sequence[Any], key: Any) -> tuple[int, int]:
    """Run binary_search while counting; return (operations, iterations).

    rc = -1, low = 0                 -> 1 each
    high = len(my_list) - 1          -> 3 (len call, -, =)
    rc == -1 and low <= high         -> 3 per iteration (==, and, <=)
    mid = (low + high) // 2          -> 3 per iteration (+, //, =)
    if key < my_list[mid]            -> 1
    elif key > my_list[mid]          -> 1 (only if the first check failed)
    high = mid - 1 / low = mid + 1   -> 2
    rc = mid                         -> 1
    return rc                        -> 1
    """
    ops = 5
    iterations = 0
    rc = -1
    low = 0
    high = len(my_list) - 1

    while rc == -1 and low <= high:
        iterations += 1
        ops += 3 + 3
        mid = (low + high) // 2
        ops += 1
        if key < my_list[mid]:
            ops += 2
            high = mid - 1
        else:
            ops += 1
            if key > my_list[mid]:
                ops += 2
                low = mid + 1
            else:
                ops += 1
                rc = mid

    return ops + 1, iterations


def binary_search_bisect(my_list: Sequence[Any], key: Any) -> int:
    """Binary search using the standard library (leftmost match, or -1)."""
    i = bisect_left(my_list, key)
    if i < len(my_list) and my_list[i] == key:
        return i
    return -1


def max_iterations(n: int) -> int:
    """Worst-case loop iterations for n elements: floor(log2 n) + 1."""
    return n.bit_length()


if __name__ == "__main__":
    data = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    for i, value in enumerate(data):
        assert binary_search(data, value) == i
        assert binary_search_bisect(data, value) == i
    for missing in (0, 1, 4, 6, 12, 18, 24, 100):
        assert binary_search(data, missing) == -1
        assert binary_search_bisect(data, missing) == -1
    assert binary_search([], 5) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 4) == -1
    assert binary_search(["apple", "banana", "cherry"], "banana") == 1

    # With duplicates binary_search returns *an* index; bisect the leftmost
    dupes = [1, 2, 2, 2, 3]
    assert dupes[binary_search(dupes, 2)] == 2
    assert binary_search_bisect(dupes, 2) == 1

    # The loop never runs more than floor(log2 n) + 1 times, and an
    # unsuccessful search always reaches that worst case for some key.
    for n in range(1, 600):
        values = list(range(0, 2 * n, 2))          # even numbers only
        misses = range(-1, 2 * n + 1, 2)           # odd numbers: never found
        worst = 0
        for key in misses:
            ops, iterations = binary_search_op_count(values, key)
            assert iterations <= max_iterations(n)
            # at most 10 operations per iteration + 6 outside the loop
            assert ops <= 10 * iterations + 6
            worst = max(worst, iterations)
        assert worst == max_iterations(n)
        for key in values:
            assert binary_search_op_count(values, key)[1] <= max_iterations(n)

    # Doubling n adds only one more iteration in the worst case
    assert max_iterations(1_000_000) == 20
    assert max_iterations(2_000_000) == 21

    # Python ints never overflow, so (low + high) // 2 is always safe
    big = 10**30
    assert (big + big) // 2 == big

    print("binary_search(data, 13) =", binary_search(data, 13))
    print("worst-case iterations for n = 1,000,000:", max_iterations(1_000_000))
    print("all binary search tests passed")
