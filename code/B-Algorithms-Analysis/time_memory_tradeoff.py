"""Time vs memory: two ways to check a list for duplicate values.

``has_duplicates_slow`` uses almost no extra memory but compares every pair
of values (O(n^2) time). ``has_duplicates_fast`` remembers the values it has
already seen in a set, using O(n) extra memory to get O(n) average time.

``count_common`` / ``count_common_fast`` are the practice question from
"Asymptotic Notation" and its faster, set-based answer.
"""

from collections.abc import Hashable, Sequence


def has_duplicates_slow(values: Sequence[object]) -> bool:
    """Compare every pair: O(n^2) time, O(1) extra memory."""
    n = len(values)
    for i in range(n):
        for j in range(i + 1, n):
            if values[i] == values[j]:
                return True
    return False


def has_duplicates_fast(values: Sequence[Hashable]) -> bool:
    """Remember what we've seen: O(n) average time, O(n) extra memory."""
    seen = set()
    for value in values:
        if value in seen:
            return True
        seen.add(value)
    return False


def count_common(values: list[int], others: list[int]) -> int:
    count = 0
    for v in values:
        if v in others:
            count += 1
    return count


def count_common_fast(values: list[int], others: list[int]) -> int:
    """Same result as count_common, but O(n + m) on average instead of O(nm).

    Building the set costs O(m) time and memory; after that each `in`
    check is O(1) on average instead of a linear search through `others`.
    """
    other_set = set(others)
    count = 0
    for v in values:
        if v in other_set:
            count += 1
    return count


if __name__ == "__main__":
    for values, others, expected in [
        ([], [1, 2], 0),
        ([1, 2], [], 0),
        ([1, 2, 3], [2, 3, 4], 2),
        ([2, 2, 5], [2], 2),          # each value in `values` is counted
        (list(range(500)), list(range(250, 750)), 250),
    ]:
        assert count_common(values, others) == expected
        assert count_common_fast(values, others) == expected

    cases = [
        ([], False),
        ([1], False),
        ([1, 2, 3], False),
        ([1, 2, 1], True),
        ([4, 4], True),
        (["a", "b", "c", "a"], True),
        (list(range(1000)), False),
        (list(range(1000)) + [999], True),
    ]
    for values, expected in cases:
        assert has_duplicates_slow(values) == expected
        assert has_duplicates_fast(values) == expected

    print(has_duplicates_slow([3, 1, 4, 1, 5]))   # True
    print(has_duplicates_fast([3, 1, 4, 5, 9]))   # False
    print("all time/memory trade-off tests passed")
