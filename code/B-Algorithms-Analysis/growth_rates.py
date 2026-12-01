"""Growth rates: a table of values and a timing experiment.

Run this file to see

1. how fast the common growth-rate functions grow as n increases, and
2. how the measured running time of real Python code changes when the
   amount of data doubles, for code with different growth rates.

Timings depend on your computer, so the experiment only prints them; the
asserts check the helper functions, not the clock.
"""

import math
import random
import time
import timeit
from bisect import bisect_left
from collections.abc import Callable

GROWTH_RATES: dict[str, Callable[[int], float]] = {
    "1": lambda n: 1,
    "log n": lambda n: math.log2(n),
    "n": lambda n: n,
    "n log n": lambda n: n * math.log2(n),
    "n^2": lambda n: n**2,
    "n^3": lambda n: n**3,
    "2^n": lambda n: 2**n,
}


def growth_table(sizes: list[int]) -> list[list[str]]:
    """Return rows of [name, f(n1), f(n2), ...] for each growth rate."""
    rows = []
    for name, f in GROWTH_RATES.items():
        cells = [name]
        for n in sizes:
            value = f(n)
            if value < 10**15:
                cells.append(f"{value:,.0f}")
            else:
                # 2**1_000_000 is too big for a float; math.log10 still works
                cells.append(f"~10^{math.floor(math.log10(value)):,}")
        rows.append(cells)
    return rows


# ---- one function per growth rate ---------------------------------------

def constant_get_first(data: list[int]) -> int:
    """O(1): indexing a list does not depend on its length."""
    return data[0]


def logarithmic_search(data: list[int]) -> int:
    """O(log n): binary search (via bisect) in a sorted list."""
    return bisect_left(data, -1)


def linear_sum(data: list[int]) -> int:
    """O(n): look at every element once."""
    total = 0
    for value in data:
        total += value
    return total


def loglinear_sort(data: list[int]) -> list[int]:
    """O(n log n): sorting (Python's sort is O(n log n) in the worst case)."""
    return sorted(data, reverse=True)


def quadratic_pairs(data: list[int]) -> int:
    """O(n^2): look at every pair of elements."""
    count = 0
    n = len(data)
    for i in range(n):
        for j in range(i + 1, n):
            if data[i] < data[j]:
                count += 1
    return count


def time_it(func: Callable[[list[int]], object], data: list[int],
            repeat: int = 2) -> float:
    """Return the time (in seconds) of one call of func(data).

    timeit.Timer.autorange() calls func enough times to take at least
    0.2 seconds, which makes even very fast calls measurable. The best of
    `repeat` such measurements is used to reduce noise.
    """
    timer = timeit.Timer(lambda: func(data), timer=time.perf_counter)
    best = math.inf
    for _ in range(repeat):
        number, total = timer.autorange()
        best = min(best, total / number)
    return best


def make_data(n: int, shuffled: bool) -> list[int]:
    """Return the numbers 0..n-1, sorted or in a reproducible random order."""
    data = list(range(n))
    if shuffled:
        random.Random(n).shuffle(data)
    return data


def doubling_experiment(func: Callable[[list[int]], object],
                        sizes: list[int],
                        shuffled: bool = False) -> list[tuple[int, float]]:
    """Time func on lists of each size; return [(n, seconds), ...].

    Python's sort is adaptive (already sorted input takes only O(n)), so
    pass shuffled=True when timing a sort.
    """
    results = []
    for n in sizes:
        data = make_data(n, shuffled)
        results.append((n, time_it(func, data)))
    return results


if __name__ == "__main__":
    # helper functions are correct
    assert constant_get_first([7, 8, 9]) == 7
    assert logarithmic_search(list(range(10))) == 0
    assert linear_sum(list(range(101))) == 5050
    assert linear_sum([]) == 0
    assert loglinear_sort([3, 1, 2]) == [3, 2, 1]
    assert quadratic_pairs([1, 2, 3]) == 3        # (1,2) (1,3) (2,3)
    assert quadratic_pairs([3, 2, 1]) == 0
    assert quadratic_pairs([]) == 0

    # the growth functions have the expected values
    assert GROWTH_RATES["log n"](1024) == 10
    assert GROWTH_RATES["n log n"](8) == 24
    assert GROWTH_RATES["2^n"](10) == 1024
    table = growth_table([10, 100, 1000])
    assert table[0] == ["1", "1", "1", "1"]
    assert table[2] == ["n", "10", "100", "1,000"]

    sizes = [10, 100, 1000, 1_000_000]
    print(f"{'f(n)':>8}" + "".join(f"{'n = ' + format(n, ','):>18}"
                                   for n in sizes))
    for row in growth_table(sizes):
        print(f"{row[0]:>8}" + "".join(f"{cell:>18}" for cell in row[1:]))

    assert sorted(make_data(50, shuffled=True)) == make_data(50, False)
    assert make_data(50, shuffled=True) == make_data(50, shuffled=True)

    big = [100_000, 200_000, 400_000]
    experiments = [
        ("O(1)       data[0]", constant_get_first, big, False),
        ("O(log n)   bisect", logarithmic_search, big, False),
        ("O(n)       sum loop", linear_sum, big, False),
        ("O(n log n) sorted", loglinear_sort, big, True),
        ("O(n^2)     all pairs", quadratic_pairs, [500, 1000, 2000], False),
    ]
    print("\nTime for one call as n doubles (x = this time / previous time)")
    for label, func, exp_sizes, shuffled in experiments:
        results = doubling_experiment(func, exp_sizes, shuffled)
        assert [n for n, _ in results] == exp_sizes
        assert all(seconds > 0 for _, seconds in results)
        parts = []
        previous = None
        for n, seconds in results:
            ratio = "" if previous is None else f" (x{seconds / previous:.1f})"
            parts.append(f"n={n:>7,}: {seconds * 1e6:>9,.2f} us{ratio}")
            previous = seconds
        print(f"{label:<21}" + " | ".join(parts))

    print("\nall growth rate tests passed")
