"""Recursion drawbacks in Python, and the usual ways around them.

Accompanies the "Drawbacks of Recursion and Caution" page:
- naive recursive Fibonacci repeats work (exponential number of calls),
- memoization with functools.lru_cache / functools.cache fixes the repeats,
- an iterative version avoids recursion entirely,
- an explicit stack can replace the run-time stack for deep recursion.
"""

import sys
from functools import lru_cache

call_count = 0


def fib_naive(n: int) -> int:
    """Return the nth Fibonacci number (fib(0) = 0, fib(1) = 1). O(2^n) calls."""
    global call_count
    call_count += 1
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


@lru_cache(maxsize=None)
def fib_memo(n: int) -> int:
    """Same recursion, but each fib(k) is computed only once: O(n) calls."""
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


def fib_iterative(n: int) -> int:
    """Bottom-up Fibonacci: O(n) time, O(1) extra space, no recursion."""
    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


def factorial_tail(n: int, accumulator: int = 1) -> int:
    # Tail-recursive in form, but Python still pushes a new frame for every call,
    # so this hits the recursion limit just like the ordinary version.
    if n <= 1:
        return accumulator
    return factorial_tail(n - 1, n * accumulator)


def sum_nested(data: list) -> int:
    """Recursively sum all integers in an arbitrarily nested list."""
    total = 0
    for item in data:
        if isinstance(item, list):
            total += sum_nested(item)
        else:
            total += item
    return total


def sum_nested_iterative(data: list) -> int:
    """Same result as sum_nested, using an explicit stack instead of recursion."""
    total = 0
    stack = [data]               # our own stack replaces the run-time stack
    while stack:
        current = stack.pop()
        for item in current:
            if isinstance(item, list):
                stack.append(item)
            else:
                total += item
    return total


if __name__ == "__main__":
    call_count = 0
    print(fib_naive(20), "computed with", call_count, "calls")   # 6765 ... 21891 calls
    assert fib_naive(20) == 6765

    # fib_naive(n) makes 2 * fib(n + 1) - 1 calls in total
    for n in range(0, 20):
        call_count = 0
        fib_naive(n)
        assert call_count == 2 * fib_iterative(n + 1) - 1, n

    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert [fib_iterative(n) for n in range(11)] == expected
    assert [fib_memo(n) for n in range(11)] == expected
    assert fib_memo(90) == fib_iterative(90) == 2880067194370816120
    assert fib_memo.cache_info().currsize == 91

    # fib_memo is still recursive: a cold call far beyond the recursion limit fails
    fib_memo.cache_clear()
    try:
        fib_memo(sys.getrecursionlimit() + 100)
    except RecursionError:
        pass
    else:
        raise AssertionError("expected RecursionError")
    # ...but the iterative version handles it easily
    assert fib_iterative(5000) > 0

    # no tail call optimisation: the tail-recursive form still overflows the stack
    assert factorial_tail(0) == 1
    assert factorial_tail(5) == 120
    try:
        factorial_tail(sys.getrecursionlimit() + 100)
    except RecursionError:
        pass
    else:
        raise AssertionError("expected RecursionError")

    assert sum_nested([]) == 0
    assert sum_nested([1, [2, 3], [[4]], [], [5, [6, [7]]]]) == 28
    assert sum_nested_iterative([1, [2, 3], [[4]], [], [5, [6, [7]]]]) == 28

    # a list nested 5000 levels deep: recursion fails, the explicit stack does not
    deep: list = [1]
    for _ in range(5000):
        deep = [deep]
    try:
        sum_nested(deep)
    except RecursionError:
        pass
    else:
        raise AssertionError("expected RecursionError")
    assert sum_nested_iterative(deep) == 1

    print("All drawbacks tests passed.")
