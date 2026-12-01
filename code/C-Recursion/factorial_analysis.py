"""Checking the operation count T(n) = 6n - 3 for the recursive factorial.

This accompanies the "Analysis of a Recursive Function" page. The function
below is the same recursive factorial, instrumented so that it counts the
operations exactly the way the page counts them:

    rc = 1                         # 1
    if n > 1:                      # 1
        rc = n * factorial(n - 1)  # 3 + T(n-1)   (the =, * and -)
    return rc                      # 1
"""


def factorial_counted(n: int) -> tuple[int, int]:
    """Return (n!, number of operations performed) for the recursive factorial."""
    ops = 0
    rc = 1                                    # rc = 1
    ops += 1
    ops += 1                                  # n > 1
    if n > 1:
        sub_result, sub_ops = factorial_counted(n - 1)
        rc = n * sub_result                   # =, * and -
        ops += 3 + sub_ops                    # 3 + T(n-1)
    ops += 1                                  # return rc
    return rc, ops


def t_closed_form(n: int) -> int:
    """The closed form derived on the page: T(0) = T(1) = 3, otherwise 6n - 3."""
    return 3 if n <= 1 else 6 * n - 3


def t_recurrence(n: int) -> int:
    """The recurrence T(n) = 6 + T(n-1) with base cases T(0) = T(1) = 3."""
    return 3 if n <= 1 else 6 + t_recurrence(n - 1)


if __name__ == "__main__":
    for n in range(0, 8):
        value, ops = factorial_counted(n)
        print(f"n = {n}: {n}! = {value}, operations = {ops}")

    assert factorial_counted(0) == (1, 3)
    assert factorial_counted(1) == (1, 3)
    assert factorial_counted(2) == (2, 9)
    assert factorial_counted(4) == (24, 21)
    for n in range(0, 500):
        _, ops = factorial_counted(n)
        assert ops == t_closed_form(n) == t_recurrence(n), n
        if n >= 1:
            assert ops == 6 * n - 3   # also true for n == 1 (6 - 3 == 3)

    print("All factorial analysis tests passed.")
