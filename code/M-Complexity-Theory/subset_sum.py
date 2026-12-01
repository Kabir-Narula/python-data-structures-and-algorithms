"""Subset sum: an NP-complete decision problem.

Question: given a list of integers and a target, is there a subset of the
numbers that adds up to exactly the target? (yes / no)

* solve_brute_force tries every subset: 2**n of them, exponential time.
* verify checks a proposed answer (a "certificate") in polynomial time.

Being easy to verify but (as far as anyone knows) hard to solve is exactly
what puts a problem in NP but, unless P = NP, not in P.
"""
from __future__ import annotations

from itertools import combinations
from typing import Optional, Sequence


def verify(numbers: Sequence[int], target: int,
           certificate: Sequence[int]) -> bool:
    """Polynomial-time verifier.

    certificate is a list of distinct indices into numbers. Runs in O(n):
    one pass to check the indices, one pass to add them up.
    """
    if len(set(certificate)) != len(certificate):
        return False                      # an index used twice is cheating
    if any(not 0 <= i < len(numbers) for i in certificate):
        return False
    return sum(numbers[i] for i in certificate) == target


def solve_brute_force(numbers: Sequence[int],
                      target: int) -> tuple[Optional[list[int]], int]:
    """Exponential-time solver: try all 2**n subsets.

    Returns (indices of a subset that works or None, subsets examined).
    """
    examined = 0
    n = len(numbers)
    for size in range(n + 1):
        for subset in combinations(range(n), size):
            examined += 1
            if verify(numbers, target, subset):
                return list(subset), examined
    return None, examined


def solve_dynamic_programming(numbers: Sequence[int], target: int) -> bool:
    """O(n * target) for non-negative numbers.

    This looks polynomial but is "pseudo-polynomial": the running time grows
    with the VALUE of target, which is exponential in the number of digits
    needed to write it down. So it does not show that subset sum is in P.
    """
    if target < 0 or any(x < 0 for x in numbers):
        raise ValueError("this version needs non-negative numbers and target")
    reachable = [True] + [False] * target   # reachable[s]: some subset sums to s
    for x in numbers:
        for s in range(target, x - 1, -1):  # go downwards so x is used once
            if reachable[s - x]:
                reachable[s] = True
    return reachable[target]


if __name__ == "__main__":
    import random

    nums = [3, 34, 4, 12, 5, 2]
    answer, tried = solve_brute_force(nums, 9)
    assert answer is not None and verify(nums, 9, answer)
    print("subset for 9:", [nums[i] for i in answer])   # subset for 9: [4, 5]
    answer, tried = solve_brute_force(nums, 30)
    assert answer is None and tried == 2 ** len(nums)    # every subset tried
    print("no subset for 30 after trying", tried, "subsets")  # 64 subsets

    # The verifier rejects bad certificates.
    assert verify(nums, 9, [2, 4])           # 4 + 5
    assert not verify(nums, 9, [0, 0, 0])    # 3 used three times
    assert not verify(nums, 9, [99])         # index out of range
    assert not verify(nums, 9, [0, 1])       # 3 + 34 != 9

    # Edge cases: the empty subset sums to 0.
    assert solve_brute_force([], 0) == ([], 1)
    assert solve_brute_force([], 5) == (None, 1)
    assert verify([], 0, [])

    # A "no" instance makes brute force examine all 2**n subsets.
    for n in (5, 10, 15):
        _, tried = solve_brute_force([2] * n, 1)   # odd target: impossible
        assert tried == 2 ** n
        print(f"n = {n:2}: {tried} subsets examined")

    # Cross-check the three approaches on random small instances.
    rng = random.Random(3)
    for _ in range(300):
        nums = [rng.randrange(0, 20) for _ in range(rng.randrange(0, 9))]
        target = rng.randrange(0, 60)
        answer, _ = solve_brute_force(nums, target)
        assert (answer is not None) == solve_dynamic_programming(nums, target)
        if answer is not None:
            assert verify(nums, target, answer)

    # Snippets from the page's "problems in P" list and practice answers.
    def is_sorted(a: Sequence[int]) -> bool:
        return all(a[i] <= a[i + 1] for i in range(len(a) - 1))

    assert is_sorted([]) and is_sorted([1]) and is_sorted([1, 2, 2, 5])
    assert not is_sorted([2, 1])

    def has_duplicate(a: Sequence[int]) -> bool:
        return len(set(a)) != len(a)

    assert has_duplicate([1, 2, 1]) and not has_duplicate([1, 2, 3])

    def valid_3_colouring(graph: dict, colour: dict) -> bool:
        return all(colour[u] != colour[v] for u in graph for v in graph[u])

    triangle = {"a": ["b", "c"], "b": ["a", "c"], "c": ["a", "b"]}
    assert valid_3_colouring(triangle, {"a": 0, "b": 1, "c": 2})
    assert not valid_3_colouring(triangle, {"a": 0, "b": 0, "c": 2})
    assert 2 ** 35 <= 6e10 < 2 ** 36

    print("all subset sum tests passed")
