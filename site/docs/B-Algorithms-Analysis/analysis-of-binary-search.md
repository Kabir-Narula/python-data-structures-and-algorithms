---
id: analysis-of-binary-search
title: "Example 2: Analysis of Binary Search"
sidebar_position: 8
description: "Example of analysis of a binary search"
---

# Example 2: Analysis of Binary Search

The analysis of a binary search is not the same as that of linear search because the loop of a binary search does not follow the pattern of going from the start of the array all the way to the end. It starts in the middle of an array and jump around. Not every element will be considered during the search process so this will be a bit different.

:::info

A ***binary search*** can only be done to lists if two criteria are true:

1. the list must be sorted
2. access to any element given its position must have a constant run time.

:::

```python
def binary_search(my_list, key):
    rc = -1
    low = 0
    high = len(my_list) - 1

    while rc == -1 and low <= high:
        mid = (low + high) // 2
        if key < my_list[mid]:
            high = mid - 1
        elif key > my_list[mid]:
            low = mid + 1
        else:
            rc = mid

    return rc
```

In the above code, there are two variables low and high. These represent the first and last index of the elements where key may be located. In other words, the only possible places key may exist is somewhere between my\_list\[low\] and my\_list\[high\] inclusive. In each iteration of the while loop we check the middle element between them. If key is smaller than the middle element, we move the high marker so that it is to one element before the middle one. If key is bigger, we move the low marker one element after the middle one. In other words we eliminate half of the remaining possibilities of key's location after each iteration of the while loop. We stop when we either find it or we have eliminated all possible locations for key.

## Analysis of an unsuccessful search

Similar to a linear search we should analyze the run time for what happens in its worst case. In this case, it is also performing an unsuccessful search

Let n represent the size of the array

Let T(n) represent the number of operations needed to find key within the array

In a binary search the following operators are done exactly one time:

```python
    rc = -1                   # 1
    low = 0                   # 1
    high = len(my_list) - 1   # 1 operator here + 1 function call + 1 operation for assignment

    return rc                 # 1
```

The following are done for each iteration within the loop:

```python
    rc == -1 and low <= high   # 3 ops per iteration of loop
    mid = (low + high) // 2    # 3 ops per iteration of loop
```

Within the loop there is also an if/else if/else statement. there are 3 paths through this statement. The path that would lead to the highest operation count would be to follow the else-if. The reason is that we would end up doing both checks. and there are more operations in the else-if than the else statement. Thus, we should use that pathway

```python
if key < my_list[mid]:          # <---check this (1 op)
    high = mid - 1              # <---skip, check fails
elif key > my_list[mid]:        # <---check (1 op)
    low = mid + 1               # <---do this (2 ops)
else:                           # <---skip
    rc = mid                    # <---skip
```

Thus what we can say is that each time the loop runs, it will perform 10 operations at worst

### Number of Loop Iterations

The next question then is to figure out how many times this loop will run. We are of course assuming that the search will fail. Thus, the only way for this loop to stop is for low\<=high to become untrue.

When we started off we have n elements to search. After one iteration through the loop we have approximately half of the original number of elements. After one more iteration we eliminate another half of the remaining elements.

the last iteration would involve only 1 element because low == high == mid, after that we would end up with low \> high

Lets look at the pattern of the relationship between number elements within the search set and the iteration number.

| Loop iteration | Number of elements between low and high inclusive (approx) | Denominator |
|---|---|---|
| 1 | $n = {n \over 1}$ | $1 = 2^0$ |
| 2 | $n\over2$ | $2 = 2^1$ |
| 3 | ${n\over2}/2 = {n\over4}$ | $4 = 2^2$ |
| 4 | ${n\over4}/2 = {n\over8}$ | $8 = 2^3$ |
| 5 | ${n\over8}/2 = {n\over16}$ | $16 = 2^4$ |
| ... | ... | ... |
| ?? | $1 = {n \over n}$ | $n = 2^ ?$ |

Now look at the exponent 2 was raised to in the denominator and the relationship with its loop iteration. If we can find what we need to raise 2 to in order to get n we will be able to find the number of iterations the loop will run.

By definition:

${b^x} = a$ iff $\log_b a = x$

In other words, $x$ is the exponent we need to raise $b$ to in order to get $a$ . That value is $\log_b a$. Applied to our situation, the exponent we must raise $2$ to in order to get $n$ would be $\log_2 n$.

Our loop runs one time more than the exponent... thus our loop will run $1+\log n$ time.

Putting these ideas together, we can summarize the operation counts as follows:

```python
def binary_search(my_list, key):
    rc = -1                             # 1
    low = 0                             # 1
    high = len(my_list) - 1             # 3

    while rc == -1 and low <= high:     # 3 * (1 + log n)
        mid = (low + high) // 2         # 3 * (1 + log n)
        if key < my_list[mid]:          # (1 + log n)
            high = mid - 1
        elif key > my_list[mid]:        # (1 + log n)
            low = mid + 1               # 2 * (1 + log n)
        else:
            rc = mid

    return rc                           # 1
```

Adding it all up we find the following expression for $T(n)$

$$
\begin{aligned}
T(n) &= 10 ( 1 + \log n) + 6 \\
&= 10 + 10\log n + 6 \\
&= (10( \log n)) + 16
\end{aligned}
$$

The dominating term is $10(\log n)$ . Thus, $T(n)$ is $O(\log n)$

## Calculating the middle: a C/C++ concern that Python doesn't have

The C++ version of this function in the original notes calculates the middle as `low + (high - low) / 2` instead of `(low + high) / 2`. Both give the same answer, but in C/C++ an `int` has a fixed number of bits, so if `low` and `high` are both very large, `low + high` can be too big to store (an *integer overflow*) and the result becomes garbage. Python integers never overflow (they grow as needed), so `(low + high) // 2` is always safe in Python and is what the code above uses.

The C++ version also declares `mid` on its own line before the loop. With those two differences its count was:

$$
\begin{aligned}
T(n) &= 11 ( 1 + \log n) + 7 \\
&= 11 + 11\log n + 7 \\
&= (11( \log n)) + 17
\end{aligned}
$$

because `low + (high - low) / 2` with its assignment is 4 operations instead of 3, and declaring `mid` adds 1 operation that is done once. The dominating term is $11(\log n)$, and so this version is also $O(\log n)$. As with linear search, different ways of writing the same algorithm change the constants, not the growth rate.

## How many iterations exactly?

:::info Added for the Python edition
A more precise loop count, checked by running the code.
:::

Because each iteration leaves *about* half of the elements, $1 + \log n$ is an approximation. Halving with integer division, an unsuccessful search on $n$ elements runs the loop at most

$$
\lfloor \log_2 n \rfloor + 1
$$

times (for $n \geq 1$), and some keys do take exactly that many. In Python this number is `n.bit_length()`, the number of binary digits needed to write $n$. For example, a list of 1,000,000 items needs at most 20 iterations, and a list of 2,000,000 items needs at most 21: doubling the data adds just **one** iteration. That is the logarithmic growth rate from the growth rates section.

`code/B-Algorithms-Analysis/binary_search.py` contains an instrumented copy of `binary_search` that returns the number of operations and iterations. Its tests search for every missing value in lists of every size from 1 to 599 and check that the loop never runs more than `n.bit_length()` times, that some search takes exactly that many, and that no search does more than $10$ operations per iteration plus $6$.

## Binary search in Python's standard library

:::info Added for the Python edition
The `bisect` module provides binary search on sorted lists.
:::

The `bisect` module implements binary search. `bisect_left(a, x)` returns the leftmost position where `x` could be inserted into the sorted list `a` while keeping it sorted. If `x` is in the list, that position is the index of its first occurrence, so a search that returns -1 for a missing key looks like this:

```python
from bisect import bisect_left


def binary_search_bisect(my_list: Sequence[Any], key: Any) -> int:
    """Binary search using the standard library (leftmost match, or -1)."""
    i = bisect_left(my_list, key)
    if i < len(my_list) and my_list[i] == key:
        return i
    return -1


data = [2, 3, 5, 7, 11, 13, 17, 19, 23]
print(binary_search_bisect(data, 13))   # 5
print(binary_search_bisect(data, 4))    # -1
```

Note the difference when the list contains duplicates: `binary_search` above returns the index of *a* matching element (whichever one it happens to land on), while `bisect_left` always finds the *first* one. `bisect.insort(a, x)` inserts `x` in sorted position. It finds the position in $O(\log n)$ comparisons, but the insertion itself still has to shift elements, so `insort` is $O(n)$ overall.

:::caution

Binary search only works if both criteria in the box at the top of this page hold. If the list is not sorted, `binary_search` and `bisect` don't raise an error; they just quietly give wrong answers. And the second criterion is why binary search is done on Python lists (constant-time indexing) but not on linked lists, where reaching the middle element takes $O(n)$ steps.

:::

## Comparing linear and binary search

:::info Added for the Python edition
A side-by-side summary of the two searches analysed in this chapter.
:::

| | Linear search | Binary search |
|---|---|---|
| Requires sorted data | No | Yes |
| Requires constant-time access by index | No (works on linked lists too) | Yes |
| Worst case | $O(n)$ | $O(\log n)$ |
| Loop iterations for $n = 1{,}000{,}000$ (worst case) | 1,000,000 | 20 |
| Python built-in | `in`, `list.index` | `bisect` module |

If you only search once, sorting first ($O(n \log n)$) just to do one binary search is slower than a single linear search. Binary search pays off when you search the same sorted data many times.

## Practice questions

:::info Added for the Python edition
Exercises on binary search and its analysis.
:::

1. Trace `binary_search([2, 3, 5, 7, 11, 13, 17, 19, 23], 4)` by hand: list the values of `low`, `high` and `mid` on each iteration. How many iterations were there? Compare with `n.bit_length()` for $n = 9$.
2. Rewrite `binary_search` recursively, passing `low` and `high` as parameters. What is the maximum recursion depth for a list of 1,000,000 items? Is Python's default recursion limit a problem?
3. Modify `binary_search` so that it returns the index of the **first** occurrence of key when there are duplicates, and check your answer against `bisect_left`.
4. A sorted list has 1,000 items. Roughly how many items would it need for the worst-case number of binary search iterations to double?
