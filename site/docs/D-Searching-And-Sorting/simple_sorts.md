---
id: simple_sorts
title: "Simple Sorts"
sidebar_position: 18
description: "description of bubble, selection and insertion sorts"
---

# Simple Sorts

The first 3 sorting algorithms are fairly straight forward. They are all O($n^2$). They are also the easiest to understand. We will give a brief description of each below.

# Bubble Sort

Bubble sort is called bubble sort because the algorithm repeatedly bubbles the largest item within the list to the back/end of the list.

## Algorithm

1. start with first pair of numbers
2. compare them and if they are not correctly ordered, swap them
3. go through every pair in list doing the above 2 steps
4. repeat the above 3 steps n-1 times (ie go through entire array n-1 times) and you will sort the array

## Animation

[http://cathyatseneca.github.io/DSAnim/web/bubble.html](http://cathyatseneca.github.io/DSAnim/web/bubble.html)

## Implementation

```python
def bubble_sort(my_list: list) -> None:
    n = len(my_list)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if my_list[j] > my_list[j + 1]:
                my_list[j], my_list[j + 1] = my_list[j + 1], my_list[j]
```

## How the Python Code Works

:::info Added for the Python edition
This section explains the Python details in the implementation and gives its analysis.
:::

- `my_list[j], my_list[j + 1] = my_list[j + 1], my_list[j]` is Python's tuple-unpacking swap. The right side is evaluated first (creating a temporary tuple), then assigned to the left side, so no separate temporary variable is needed.
- After pass `i`, the largest `i + 1` values are in their final places at the end of the list. That is why the inner loop stops at `n - 1 - i`: there is no need to compare values that are already in place.
- The function sorts the list **in place** and returns `None`, just like Python's `list.sort()`. Because Python passes a reference to the list object, the caller's list is the one that gets sorted.

The inner loop runs $(n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2}$ times in total, no matter what the data looks like, so this version of bubble sort is $O(n^2)$ even when the list is already sorted.

## Improvement: Stopping Early

:::info Added for the Python edition
This section shows a common improvement to bubble sort.
:::

If a complete pass through the list makes no swaps, every pair of neighbours is in order, so the list is sorted and we can stop:

```python
def bubble_sort_early_exit(my_list: list) -> None:
    """Bubble sort that stops as soon as a full pass makes no swaps.

    On an already sorted list this does only one pass: O(n) comparisons.
    """
    n = len(my_list)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if my_list[j] > my_list[j + 1]:
                my_list[j], my_list[j + 1] = my_list[j + 1], my_list[j]
                swapped = True
        if not swapped:      # no swaps means every pair is in order
            break
```

The worst and average cases are still $O(n^2)$, but on an already sorted list this version does a single pass of $n - 1$ comparisons, so its best case is $O(n)$.

# Selection Sort

Selection sort works by selecting the smallest value out of the unsorted part of the array and placing it at the back of the sorted part of the array.

## Algorithm

1. find the smallest number in the between index 0 and n-1
2. swap it with the value at index 0
3. repeat above 2 steps each time, starting at one index higher than previous and swapping into that position

## Animation

[http://cathyatseneca.github.io/DSAnim/web/selection.html](http://cathyatseneca.github.io/DSAnim/web/selection.html)

## Implementation

```python
def selection_sort(my_list: list) -> None:

    n = len(my_list)
    for i in range(n - 1):
        min_idx = i  # record the index of the smallest value,
                     # initialized with where the smallest value may be found
        for j in range(i + 1, n):              # go through list,
            if my_list[j] < my_list[min_idx]:  # and every time we find a smaller value,
                min_idx = j                    # record its index (note how nothing has moved at this point.)

        if min_idx != i:
            my_list[min_idx], my_list[i] = my_list[i], my_list[min_idx]
```

## Analysis

:::info Added for the Python edition
This section gives the analysis of selection sort.
:::

Like bubble sort, the inner loop always runs $\frac{n(n-1)}{2}$ times, so selection sort does $O(n^2)$ comparisons in every case, even on a sorted list. However, it makes at most $n - 1$ swaps, one per pass. That can matter when moving data is much more expensive than comparing it.

Selection sort is **not stable**. For example, sorting `[2a, 1a, 2b, 1b]` (where the letters only label equal values) gives `[1a, 1b, 2b, 2a]`: the swap in the second pass moves `2a` past `2b`.

# Insertion Sort

Insertion sort is called insertion sort because the algorithm repeatedly inserts a value into the part of the array that is already sorted. It essentially chops the array into two pieces. The first piece is sorted, the second is not. We repeatedly take a value/number from the second piece and insert it into the already sorted first piece of the array.

## Algorithm

1. start with the second value in the list (note that the first piece/portion of the list contains just the first value initially.)
2. put that value into a temporary variable. This makes it possible to move items into the spot the second value occupies at the time and this spot is now considered to be an empty spot in the sorted piece/portion of the array.
3. if, when compared with the last value in the first piece/portion of the list, the value in the temporary variable should go into the empty spot, put it in.
4. otherwise, move the last value in the sorted piece/portion part into the empty spot.
5. repeat steps 3 to 4 until the value in the tempprary variable is placed somewhere into the first sorted piece/portion of the array.
6. repeat steps 2 to 5 for every vakue in the second piece/portion/part of the array until all values are placed in the first part.

## Animation

[http://cathyatseneca.github.io/DSAnim/web/insertion.html](http://cathyatseneca.github.io/DSAnim/web/insertion.html)

## Implementation

```python
def insertion_sort(my_list: list) -> None:
    for i in range(1, len(my_list)):
        curr = my_list[i]  # store the first number in the unsorted part of
                           # of array into curr
        j = i
        while j > 0 and my_list[j - 1] > curr:       # this loop shifts value within sorted part of array
            my_list[j] = my_list[j - 1]              # to open a spot for curr
            j -= 1
        my_list[j] = curr
```

## Tracing Insertion Sort

:::info Added for the Python edition
This section traces insertion sort on a small list and gives its analysis.
:::

Here is `insertion_sort` on `[5, 2, 9, 1, 5, 6]`. The bar `|` separates the sorted piece (left) from the unsorted piece (right) at the start of each pass.

| i | curr | List before the pass | List after the pass |
| --- | --- | --- | --- |
| 1 | 2 | `[5 \| 2, 9, 1, 5, 6]` | `[2, 5, 9, 1, 5, 6]` |
| 2 | 9 | `[2, 5 \| 9, 1, 5, 6]` | `[2, 5, 9, 1, 5, 6]` (9 is already in place) |
| 3 | 1 | `[2, 5, 9 \| 1, 5, 6]` | `[1, 2, 5, 9, 5, 6]` (2, 5, 9 each shift right) |
| 4 | 5 | `[1, 2, 5, 9 \| 5, 6]` | `[1, 2, 5, 5, 9, 6]` (stops at the first 5, since `5 > 5` is false) |
| 5 | 6 | `[1, 2, 5, 5, 9 \| 6]` | `[1, 2, 5, 5, 6, 9]` |

```python
example = [5, 2, 9, 1, 5, 6]
insertion_sort(example)
print(example)          # [1, 2, 5, 5, 6, 9]
```

Notice two things in the trace:

- The `while` loop stops as soon as it finds a value that is not bigger than `curr`. On an already sorted list it stops immediately every time, so insertion sort does only $n - 1$ comparisons: its best case is $O(n)$. On a reverse sorted list every value shifts all the way to the front, giving $\frac{n(n-1)}{2}$ shifts: $O(n^2)$.
- Because the loop uses `>` rather than `>=`, a value never moves past an equal value, so insertion sort is **stable** (the second 5 in pass 4 stays after the first 5).

This is why insertion sort is useful even though it is $O(n^2)$: it is very fast on small lists and on lists that are almost sorted. Quick sort (later in this chapter) and Python's own Timsort both switch to insertion sort for small pieces of the list.

## Comparing the Simple Sorts

:::info Added for the Python edition
This table compares the three simple sorts.
:::

| Algorithm | Best case | Average case | Worst case | Swaps / moves (worst) | Stable? |
| --- | --- | --- | --- | --- | --- |
| Bubble sort | $O(n^2)$ ($O(n)$ with early exit) | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ swaps | yes |
| Selection sort | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ | $O(n)$ swaps | no |
| Insertion sort | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ shifts | yes |

All three sort in place using $O(1)$ extra memory. All of the code on this page, with tests for empty lists, duplicates, sorted and reverse sorted input, strings, and stability, is in `code/D-Searching-And-Sorting/simple_sorts.py`.

## Practice Questions

:::info Added for the Python edition
Try these to check your understanding of the simple sorts.
:::

1. Show the list after each pass of the outer loop when `bubble_sort` sorts `[4, 3, 2, 1]`. How many swaps happen in total?
2. Show the list after each pass of `selection_sort` on `[29, 10, 14, 37, 13]`.
3. How many comparisons does `insertion_sort` make on `[1, 2, 3, 4, 5]`? On `[5, 4, 3, 2, 1]`?
4. Modify `insertion_sort` to sort in descending order. Which single character do you need to change?
5. Change `insertion_sort` so that it takes a `key` function, like Python's `sorted(my_list, key=...)`, and compares `key(a)` with `key(b)` instead of `a` with `b`.
