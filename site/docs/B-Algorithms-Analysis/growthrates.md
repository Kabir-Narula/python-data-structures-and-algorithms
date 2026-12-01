---
id: growthrates
title: "Growth Rates"
sidebar_position: 5
description: "Growth rate descriptions"
---

# Growth Rates

## Growth Rates

Algorithms analysis is all about understanding growth rates. It is about understanding the growth in resource consumption as the amount of data increases. Typically, we describe the resource consumption growth rate of a piece of code in terms of a function (a "curve"). To help understand the implications, this section will look at graphs for some common growth rates from most efficient to least efficient.

### Constant

A constant resource need is one where the resource need does not grow. That is processing 1 piece of data takes the same amount of resource as processing 1 million pieces of data. The graph of such a growth rate looks like a horizontal line

![](./images/constant.jpg)

### Logarithmic

A logrithmic growth rate is a growth rate where the resource needs grows by one unit each time the data is doubled. This effectively means that as the amount of data gets bigger, the curve describing the growth rate gets flatter (closer to horizontal but never reaching it). The following graph shows what a curve of this nature would look like.

![](./images/log.jpg)

### Linear

A linear growth rate is a growth rate where the resource needs and the amount of data is directly proportional to each other. That is the growth rate can be described as a straight line that is not horizontal.

![](./images/linear.jpg)

### Loglinear

A loglinear growth rate is a slightly curved line. the curve is more pronounced for lower values than higher ones

![](./images/loglinear.jpg)

### Quadratic

A quadratic growth rate is one that can be described by a parabola.

![](./images/quadratic.jpg)

### Cubic

While this may look very similar to the quadratic curve, it grows significantly faster

![](./images/cubic.jpg)

### Exponential

An exponential growth rate is one where each extra unit of data requires a doubling of resource. As you can see the growth rate starts off looking like it is flat but quickly shoots up to near vertical (note that it can't actually be vertical)

![](./images/exponential.jpg)

## Growth rates in numbers

:::info Added for the Python edition
A table of values showing how quickly each growth rate climbs.
:::

The graphs above all use a small range of $n$. The table below (printed by `code/B-Algorithms-Analysis/growth_rates.py`) shows what each function is for larger values of $n$. Logarithms here are base 2.

| $f(n)$ | $n = 10$ | $n = 100$ | $n = 1{,}000$ | $n = 1{,}000{,}000$ |
|---|---|---|---|---|
| $1$ | 1 | 1 | 1 | 1 |
| $\log n$ | 3 | 7 | 10 | 20 |
| $n$ | 10 | 100 | 1,000 | 1,000,000 |
| $n \log n$ | 33 | 664 | 9,966 | 19,931,569 |
| $n^2$ | 100 | 10,000 | 1,000,000 | 1,000,000,000,000 |
| $n^3$ | 1,000 | 1,000,000 | 1,000,000,000 | about $10^{18}$ |
| $2^n$ | 1,024 | about $10^{30}$ | about $10^{301}$ | about $10^{301{,}029}$ |

If one operation took a nanosecond, $n^2$ operations for a million items would take about 17 minutes, $n^3$ would take about 32 years, and $2^n$ would take thousands of times longer than the age of the universe even for $n = 100$. Meanwhile $\log n$ for a million items is just 20 operations.

## Seeing growth rates with a timing experiment

:::info Added for the Python edition
A Python experiment that times real code as the data doubles.
:::

A simple way to see a growth rate in practice is a *doubling experiment*: time the same code on $n$ items, then $2n$, then $4n$, and look at how the time changes each time $n$ doubles.

| Growth rate | When $n$ doubles, the time is multiplied by about |
|---|---|
| $O(1)$ | 1 (no change) |
| $O(\log n)$ | 1 (it grows by only a constant amount) |
| $O(n)$ | 2 |
| $O(n \log n)$ | a little more than 2 |
| $O(n^2)$ | 4 |
| $O(n^3)$ | 8 |

The experiment in `code/B-Algorithms-Analysis/growth_rates.py` times one function for each of the first five growth rates. The core of it is:

```python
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
```

One run on a laptop printed the following (times are for a single call, in microseconds):

```text
Time for one call as n doubles (x = this time / previous time)
O(1)       data[0]   n=100,000:      0.05 us | n=200,000:      0.05 us (x1.0) | n=400,000:      0.05 us (x1.0)
O(log n)   bisect    n=100,000:      0.14 us | n=200,000:      0.16 us (x1.1) | n=400,000:      0.15 us (x0.9)
O(n)       sum loop  n=100,000:  2,199.47 us | n=200,000:  4,886.70 us (x2.2) | n=400,000: 10,101.05 us (x2.1)
O(n log n) sorted    n=100,000: 13,487.21 us | n=200,000: 32,197.20 us (x2.4) | n=400,000: 77,894.06 us (x2.4)
O(n^2)     all pairs n=    500:  4,731.55 us | n=  1,000: 19,507.23 us (x4.1) | n=  2,000: 79,582.56 us (x4.1)
```

The ratios match the table above remarkably well. Notice also that the quadratic function needed 80 ms for only 2,000 items, while the linear one handled 400,000 items in about 10 ms.

:::caution

Real timings are noisy: other programs, CPU caches and Python's own memory management all affect them, so your numbers will differ. Python's built-in `sort` is also *adaptive*: on data that is already sorted it only needs $O(n)$ time, which is why the experiment shuffles the data before timing the sort. Always run timing experiments several times and on several sizes before drawing conclusions.

:::

## Practice questions

:::info Added for the Python edition
Short exercises to check your understanding of growth rates.
:::

1. Order these from slowest-growing to fastest-growing: $n^2$, $\log n$, $2^n$, $n$, $1$, $n \log n$, $n^3$.
2. An algorithm takes 2 seconds for $n = 1000$. Roughly how long would it take for $n = 2000$ if it is linear? Quadratic? Cubic? Logarithmic?
3. Modify `growth_rates.py` to add an $O(n^3)$ function (three nested loops) and check that its time grows by about 8 times when $n$ doubles. Keep $n$ small (100 to 400)!
4. Why does `sorted()` on an already-sorted list take less time than on a shuffled list of the same size?
