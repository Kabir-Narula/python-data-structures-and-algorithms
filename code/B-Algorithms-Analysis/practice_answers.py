"""Answers to the practice questions on "How to do an analysis in 5 steps".

Each function has an instrumented twin that counts operations using the
notes' rules, and the asserts check the formula given in the comments.
"""

from collections.abc import Sequence


# 1. total: T(n) = 3n + 2, which is O(n)
def total(values: Sequence[int]) -> int:
    result = 0
    for v in values:
        result = result + v
    return result


def total_op_count(values: Sequence[int]) -> int:
    ops = 1                       # result = 0
    for _ in values:
        ops += 1                  # v takes its next value
        ops += 2                  # + and =
    return ops + 1                # return


# 2. largest: the `if` test runs n - 1 times; its body runs 0 times in the
#    best case (largest value first) and n - 1 times in the worst case
#    (values in increasing order). Either way the function is O(n).
def largest(values: Sequence[int]) -> int:
    """Return the largest value of a non-empty sequence."""
    best = values[0]
    for i in range(1, len(values)):
        if values[i] > best:
            best = values[i]
    return best


def largest_body_runs(values: Sequence[int]) -> int:
    """How many times the body of the if runs."""
    best = values[0]
    runs = 0
    for i in range(1, len(values)):
        if values[i] > best:
            best = values[i]
            runs += 1
    return runs


# 3. Two loops one after the other: n + n = 2n iterations -> O(n), not O(n^2)
def two_loops(n: int) -> int:
    """Return the total number of loop iterations."""
    iterations = 0
    for _ in range(n):
        iterations += 1
    for _ in range(n):
        iterations += 1
    return iterations


# 4. Doubling loop: runs ceil(log2 n) times for n >= 1 -> O(log n)
def doubling_iterations(n: int) -> int:
    i = 1
    iterations = 0
    while i < n:
        i = i * 2
        iterations += 1
    return iterations


if __name__ == "__main__":
    assert total([]) == 0
    assert total([1, 2, 3]) == 6
    for n in range(0, 100):
        assert total_op_count(list(range(n))) == 3 * n + 2

    assert largest([7]) == 7
    assert largest([3, 9, 2]) == 9
    assert largest([-5, -2, -9]) == -2
    n = 50
    assert largest_body_runs(list(range(n, 0, -1))) == 0          # best
    assert largest_body_runs(list(range(n))) == n - 1              # worst

    for n in range(0, 100):
        assert two_loops(n) == 2 * n

    import math
    assert doubling_iterations(1) == 0
    for n in range(2, 5000):
        assert doubling_iterations(n) == math.ceil(math.log2(n))

    print("total([1, 2, 3]) =", total([1, 2, 3]))
    print("doubling_iterations(1000) =", doubling_iterations(1000))
    print("all practice answer tests passed")
