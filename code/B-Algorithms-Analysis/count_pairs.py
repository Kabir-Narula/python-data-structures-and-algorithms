"""Practice analysis: counting pairs that add up to a target.

Used as a second worked example on "How to do an analysis in 5 steps".
The instrumented copy counts operations using the same rules as the notes
so that the result T(n) = 1.5n^2 + 1.5n + 5 (when no pair matches) can be
checked by running the code.
"""

from collections.abc import Sequence


def count_pairs(numbers: Sequence[int], target: int) -> int:
    """Return how many pairs i < j have numbers[i] + numbers[j] == target."""
    count = 0
    n = len(numbers)
    for i in range(n):
        for j in range(i + 1, n):
            if numbers[i] + numbers[j] == target:
                count += 1
    return count


def count_pairs_op_count(numbers: Sequence[int], target: int) -> int:
    """Count the operations count_pairs(numbers, target) performs.

    count = 0                          -> 1
    n = len(numbers)                   -> 2 (len call, =)
    for i in range(n)                  -> 1 (range call) + 1 per i
    for j in range(i + 1, n)           -> 2 per i (range call, +) + 1 per j
    if numbers[i] + numbers[j] == ...  -> 2 per j (+, ==)
    count += 1                         -> 1 per matching pair
    return count                       -> 1
    """
    ops = 1 + 2 + 1
    count = 0
    n = len(numbers)
    for i in range(n):
        ops += 1 + 2
        for j in range(i + 1, n):
            ops += 1 + 2
            if numbers[i] + numbers[j] == target:
                ops += 1
                count += 1
    return ops + 1


def t(n: int) -> float:
    """T(n) for a search where no pair matches: 1.5n^2 + 1.5n + 5."""
    return 1.5 * n * n + 1.5 * n + 5


if __name__ == "__main__":
    assert count_pairs([], 5) == 0
    assert count_pairs([5], 5) == 0
    assert count_pairs([1, 4, 2, 3], 5) == 2       # (1,4) and (2,3)
    assert count_pairs([2, 2, 2], 4) == 3          # every pair
    assert count_pairs([1, 2, 3], 100) == 0

    # with no matching pair, the count is exactly T(n)
    for n in range(0, 80):
        assert count_pairs_op_count([0] * n, 1) == t(n)

    # T(n) <= 2n^2 for every n >= 5 (and not for n = 4), so T(n) is O(n^2)
    assert all(t(n) <= 2 * n * n for n in range(5, 10_000))
    assert not t(4) <= 2 * 4 * 4

    print("count_pairs([1, 4, 2, 3], 5) =", count_pairs([1, 4, 2, 3], 5))
    print("T(10) =", count_pairs_op_count([0] * 10, 1))
    print("all count_pairs tests passed")
