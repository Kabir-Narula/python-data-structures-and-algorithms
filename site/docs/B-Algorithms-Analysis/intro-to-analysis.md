---
id: intro-to-analysis
title: "Algorithms Analysis"
sidebar_position: 3
description: "An introduction to the analysis of algorithms"
---

# Algorithms Analysis

## What is Algorithms Analysis

When you write a program or subprogram you should be concerned about the resource needs of the program. The two main resources to consider are time and memory. These are separate resources and depending on the situation, you may end up choosing an algorithm that uses more of one resource in order to use less of the other. Understanding this will allow you to produce better code. The resource to optimize for depends on the application and the computing system. Does the program need to finish execution within a restricted amount of time? Does the system have a limited amount of memory? There may not be one correct choice. It is important to understand the pros and cons of each algorithm and data structure for the application at hand.

The amount of resources consumed often depends on the amount of data you have. Intuitively, it makes sense that if you have more data you will need more space to store the data. It will also take more time for an algorithm to run.

:::tip

Algorithms Anaylsis does not answer the question "How much of a resource is consumed to process ***n*** pieces of data"... the real question it answers is "How much ***more*** of the same resource will it consume to process n+1 pieces of data"

:::

In other words what we really care about is the growth rate of resource consumption with respect to the data size.

And with this in mind, let us now consider the growth rates of certain functions.

## Example: trading memory for time

:::info Added for the Python edition
A small Python example of choosing between using more time and using more memory.
:::

Suppose we want to know whether a list contains any value more than once. Here are two correct solutions (from `code/B-Algorithms-Analysis/time_memory_tradeoff.py`):

```python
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


print(has_duplicates_slow([3, 1, 4, 1, 5]))   # True
print(has_duplicates_fast([3, 1, 4, 5, 9]))   # False
```

The first version uses only a couple of variables no matter how long the list is, but it compares every pair of values. If the list doubles in length, the number of pairs roughly quadruples. The second version looks at each value once, but it stores every value it has seen in a `set`, so its extra memory grows along with the list. For a list of a million numbers the second version is dramatically faster, but if memory were extremely limited (or the values could not be put in a set), the first version might be the right choice. The `O(...)` notation in the comments is explained in the next few sections.
