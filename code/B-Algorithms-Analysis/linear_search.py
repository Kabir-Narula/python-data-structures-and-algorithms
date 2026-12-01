"""Linear search, as analysed in "Example 1: Analysis of Linear Search".

Two versions are provided:

* ``linear_search`` - the for loop version that returns as soon as the key
  is found.
* ``linear_search_while`` - a single-exit version that keeps the answer in
  ``rc`` and checks ``rc == -1`` in the loop condition every iteration.

Each version also has an instrumented twin that counts operations with the
same rules used in the notes, so the formulas T(n) = 2n + 3 and
T(n) = 6n + 3 can be checked by running this file.
"""

from collections.abc import Callable, Sequence
from typing import Any


def linear_search(my_list: Sequence[Any], key: Any) -> int:
    """Return the index of the first element equal to key, or -1."""
    for i in range(0, len(my_list)):
        if my_list[i] == key:
            return i

    return -1


def linear_search_while(my_list: Sequence[Any], key: Any) -> int:
    """Single-exit linear search: same result as linear_search."""
    rc = -1
    i = 0
    while i < len(my_list) and rc == -1:
        if my_list[i] == key:
            rc = i
        i += 1
    return rc


def linear_search_enumerate(my_list: Sequence[Any], key: Any) -> int:
    """The same search written with enumerate (the more Pythonic style)."""
    for i, value in enumerate(my_list):
        if value == key:
            return i
    return -1


def linear_search_op_count(my_list: Sequence[Any], key: Any) -> int:
    """Count operations done by linear_search (rules from the notes).

    for i in range(0, len(my_list)) -> 1 (len) + 1 (range) + 1 per iteration
    if my_list[i] == key            -> 1 per iteration (the == operator)
    return i / return -1            -> 1 (whichever one runs)
    """
    ops = 2                       # len() and range() are each called once
    for i in range(0, len(my_list)):
        ops += 1                  # i takes its next value
        ops += 1                  # ==
        if my_list[i] == key:
            return ops + 1        # return i
    return ops + 1                # return -1


def linear_search_while_op_count(my_list: Sequence[Any], key: Any) -> int:
    """Count operations done by linear_search_while.

    rc = -1, i = 0                    -> 1 each
    i < len(my_list) and rc == -1     -> 4 per iteration (<, len(), and, ==)
    if my_list[i] == key              -> 1 per iteration
    rc = i                            -> 1, only when the key is found
    i += 1                            -> 1 per iteration
    return rc                         -> 1

    Like the notes, the one final check of the loop condition that ends
    the loop is not counted (it only adds a constant).
    """
    ops = 2                       # rc = -1 and i = 0
    rc = -1
    i = 0
    while i < len(my_list) and rc == -1:
        ops += 4                  # the loop condition
        ops += 1                  # ==
        if my_list[i] == key:
            ops += 1              # rc = i
            rc = i
        ops += 1                  # i += 1
        i += 1
    return ops + 1                # return rc


def holds_big_o(t: Callable[[int], float], f: Callable[[int], float],
                c: float, n0: int, n_max: int = 10_000) -> bool:
    """Check T(n) <= c*f(n) for every n in [n0, n_max].

    This cannot *prove* a big-O statement (that needs algebra for all n),
    but it is a handy sanity check of the constants chosen in a proof.
    """
    return all(t(n) <= c * f(n) for n in range(n0, n_max + 1))


if __name__ == "__main__":
    data = [5, 3, 9, 3, 7]
    for search in (linear_search, linear_search_while,
                   linear_search_enumerate):
        assert search(data, 5) == 0          # first element
        assert search(data, 7) == 4          # last element
        assert search(data, 3) == 1          # first match wins
        assert search(data, 42) == -1        # unsuccessful
        assert search([], 1) == -1           # empty list
        assert search("hello", "l") == 2     # works on any sequence
        for key in range(-1, 11):
            expected = data.index(key) if key in data else -1
            assert search(data, key) == expected

    # The built-ins do the same job
    assert (7 in data) and data.index(3) == 1 and data.count(3) == 2
    try:
        data.index(42)
    except ValueError:
        pass
    else:
        raise AssertionError("index() should raise ValueError")

    # Unsuccessful search: T(n) = 2n + 3 and 6n + 3
    for n in range(0, 300):
        values = list(range(n))
        assert linear_search_op_count(values, -1) == 2 * n + 3
        assert linear_search_while_op_count(values, -1) == 6 * n + 3

    # Successful search, key at index k: the loop runs k + 1 times
    n = 100
    values = list(range(n))
    for k in range(n):
        assert linear_search_op_count(values, k) == 2 * (k + 1) + 3
        assert linear_search_while_op_count(values, k) == 6 * (k + 1) + 4

    # Average over all positions is about n + 3 (for loop version)
    average = sum(linear_search_op_count(values, k) for k in range(n)) / n
    assert abs(average - (n + 3)) <= 2

    # Constants used in the proofs on the page
    assert holds_big_o(lambda n: 2 * n + 3, lambda n: n, c=3, n0=3)
    assert not holds_big_o(lambda n: 2 * n + 3, lambda n: n, c=3, n0=2)
    assert holds_big_o(lambda n: 6 * n + 3, lambda n: n, c=10, n0=1)
    assert holds_big_o(lambda n: 7 * n + 3, lambda n: n, c=10, n0=1)
    assert holds_big_o(lambda n: 3 * n + 3, lambda n: n, c=4, n0=3)

    print("linear_search([5, 3, 9, 3, 7], 9) =", linear_search(data, 9))
    print("T(10), for loop version   =", linear_search_op_count(range(10), -1))
    print("T(10), while loop version =",
          linear_search_while_op_count(range(10), -1))
    print("all linear search tests passed")
