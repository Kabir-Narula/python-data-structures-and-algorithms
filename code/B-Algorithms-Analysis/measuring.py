"""Measuring time and memory in Python.

Shows three standard-library tools used in "Measuring Resource Consumption":

* ``time.perf_counter`` - a high resolution clock for timing code.
* ``timeit``            - runs a snippet many times for a stable timing.
* ``tracemalloc``       - reports how much memory Python allocated.
"""

import timeit
import time
import tracemalloc
from collections.abc import Callable


def build_list(n: int) -> list[int]:
    """Return [0, 1, ..., n-1]; uses time and memory proportional to n."""
    result = []
    for i in range(n):
        result.append(i)
    return result


def seconds_taken(func: Callable[[], object]) -> float:
    """Time a single call of func with time.perf_counter."""
    start = time.perf_counter()
    func()
    return time.perf_counter() - start


def peak_memory(func: Callable[[], object]) -> int:
    """Return the peak number of bytes allocated while func runs."""
    tracemalloc.start()
    try:
        func()
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return peak


if __name__ == "__main__":
    assert build_list(0) == []
    assert build_list(5) == [0, 1, 2, 3, 4]

    t = seconds_taken(lambda: build_list(100_000))
    assert t > 0

    # timeit: total time for `number` runs of the statement
    total = timeit.timeit("build_list(10_000)", globals=globals(), number=50)
    assert total > 0

    small = peak_memory(lambda: build_list(10_000))
    large = peak_memory(lambda: build_list(100_000))
    # 10 times the data needs (roughly) 10 times the memory
    assert 5 * small < large < 20 * small

    print(f"build_list(100_000) took {t * 1000:.2f} ms")
    print(f"timeit: {total / 50 * 1000:.3f} ms per call of build_list(10_000)")
    print(f"peak memory: n=10,000 -> {small:,} bytes, "
          f"n=100,000 -> {large:,} bytes")
    print("all measuring tests passed")
