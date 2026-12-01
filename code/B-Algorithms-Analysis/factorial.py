"""Factorial example from "How to do an analysis in 5 steps".

Contains the function being analysed plus an instrumented copy that counts
operations using exactly the same rules as the notes, so the formula
T(n) = 3n + 1 can be checked by running the code.
"""

import math


def factorial(n: int) -> int:
    """Return n! for a non-negative integer n."""
    rc = 1

    # multiplying 1*x gives x, so we can skip it
    for i in range(2, n + 1):
        rc = rc * i
    return rc


def factorial_op_count(n: int) -> int:
    """Return the number of operations factorial(n) performs (n >= 1).

    Counting rules (same as the notes):
      rc = 1                -> 1
      for i in range(...)   -> 1 (range call) + 1 (the + in n + 1)
                               + 1 per loop iteration (assigning i)
      rc = rc * i           -> 2 per loop iteration (* and =)
      return rc             -> 1
    """
    ops = 1                     # rc = 1
    ops += 2                    # range() call and the + in n + 1
    for _ in range(2, n + 1):
        ops += 1                # i takes its next value
        ops += 2                # rc = rc * i
    ops += 1                    # return rc
    return ops


def factorial_while(n: int) -> int:
    """Same as factorial, but the loop counter is managed by hand."""
    rc = 1
    i = 2
    while i <= n:
        rc = rc * i
        i += 1
    return rc


def factorial_while_op_count(n: int) -> int:
    """Operations done by factorial_while(n) (n >= 1).

    rc = 1, i = 2     -> 1 each
    while i <= n      -> 1 per iteration (the final, failing test is ignored)
    rc = rc * i       -> 2 per iteration
    i += 1            -> 1 per iteration
    return rc         -> 1
    """
    ops = 2
    i = 2
    while i <= n:
        ops += 1 + 2 + 1
        i += 1
    return ops + 1


def t(n: int) -> int:
    """The simplified formula from step 4: T(n) = 3n + 1."""
    return 3 * n + 1


if __name__ == "__main__":
    # factorial is correct
    for value in range(0, 30):
        assert factorial(value) == math.factorial(value)
        assert factorial_while(value) == math.factorial(value)
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120

    # the operation count matches T(n) = 3n + 1 for every n >= 1
    for value in range(1, 200):
        assert factorial_op_count(value) == t(value), value
        assert factorial_while_op_count(value) == 4 * value - 1, value

    # T(n) is O(n): with c = 4 and n0 = 1, 3n + 1 <= 4n for all n >= 1
    assert all(t(value) <= 4 * value for value in range(1, 10_000))
    assert not t(0) <= 4 * 0    # the bound does not hold before n0

    print("factorial(5) =", factorial(5))
    print("T(10) =", factorial_op_count(10))
    print("all factorial tests passed")
