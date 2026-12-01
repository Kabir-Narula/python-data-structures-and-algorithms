---
id: measuring-resource-consumption
title: "Measuring Resource Consumption"
sidebar_position: 4
description: "Resource and resouce consumption"
---

# Measuring Resource Consumption

Analysis of algorithms is about measuring the growth of resource consumption as data size increases. Resources can be anything that has a limited supply. The top two are time and memory but these are not the only ones.

## Time Resource

Each operation that your program performs requires a small slice of time... time to load the instruction, time to perform the operation, time to store the result... The more operations you do, the more time it will take. Thus, one way that we can measure the amount of time required by an algorithm is to measure how many operations it performs.

When doing this, we make the assumption that every operation has the same time cost. Given this assumption, addition and division would take the same amount of time. This is not the case in reality but it is good enough for analysis.

## Memory Resource

The other big resource is memory. This is not calculated by operation count because the number of operations doesn't always increase memory consumption. However, we can still make a calculation on this based on variable declarations, dynamically allocated memory etc.

## Measuring Resources

To perform an analysis, the first thing we do is figure out mathematically how much resources we consume. However, as stated in the introduction, this is not a number... it is a mathematical expression that typically involves a variable for the amount of data involved. This is because we can expect that the more data we have the more resources get consumed... it takes more time to process more data, it takes more memory to store more data. The real question is really how much more.

Once we have this expression, we can then look at how the resource consumption grows with respect to the size of the data.

## Measuring time and memory in Python

:::info Added for the Python edition
Standard-library tools for measuring how long Python code takes and how much memory it uses.
:::

Counting operations is how we *analyse* an algorithm. It is still useful to *measure* real programs, both to check an analysis and to find out where a program actually spends its time. Python's standard library has the tools you need:

- `time.perf_counter()` returns the value of a high-resolution clock in seconds. Call it before and after the code, and subtract.
- `timeit` runs a piece of code many times and reports the total, which gives much more stable results for fast code.
- `tracemalloc` tracks the memory that Python allocates. `tracemalloc.get_traced_memory()` returns the current and peak number of bytes.
- `sys.getsizeof(obj)` gives the size of one object in bytes (for a list, that is the list's own array of references, not the objects inside it).

This is from `code/B-Algorithms-Analysis/measuring.py`:

```python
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


t = seconds_taken(lambda: build_list(100_000))
total = timeit.timeit("build_list(10_000)", globals=globals(), number=50)
small = peak_memory(lambda: build_list(10_000))
large = peak_memory(lambda: build_list(100_000))
print(f"build_list(100_000) took {t * 1000:.2f} ms")
print(f"timeit: {total / 50 * 1000:.3f} ms per call of build_list(10_000)")
print(f"peak memory: n=10,000 -> {small:,} bytes, "
      f"n=100,000 -> {large:,} bytes")
```

One run printed:

```text
build_list(100_000) took 3.94 ms
timeit: 0.271 ms per call of build_list(10_000)
peak memory: n=10,000 -> 393,696 bytes, n=100,000 -> 3,989,536 bytes
```

Your times will be different, because they depend on your computer and on what else it is doing. That is exactly why algorithms analysis counts operations instead of seconds. Notice, though, that ten times the data needed about ten times the memory: the *growth* is what we care about, and it shows up in measurements too.
