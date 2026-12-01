---
id: quick_sort
title: "Quick Sort"
sidebar_position: 20
description: "description of quick sort"
---

# Quick Sort

This sort is fast and does not have the extra memory requirements of MergeSort. On average its run time is $O (n~log~n)$ but it does have a worst case run time of $O(n^2)$

The quick sort algorithm is a divide and conquer strategy where it will partition an array into 3 parts: - all values smaller than a pivot value (more on this later), the pivot, and all values larger than the pivot value

This partitioning algorithm is very fast and has an O(n) run time where n is the size of the original partition.

By partitioning the array in this manner we are splitting a large array into 3 pieces. The pivots are correctly placed in the array. All values smaller than the pivot are in the front part of the array. All values larger than pivot come after the pivot.

This partitioning algorithm is then applied to the parts that are smaller/bigger than pivot. The pivot is in the right place so no need to move it.

Once the partition is small enough, insertion sort is used to sort the very small arrays. The point at which the partition becomes "small enough" is dependent on the implementation (the language, compiler or interpreter, and the machine) but it is somewhere around the 16 to 32 element range.

## Algorithm:

### Partitioning Algorithm

1. Select a pivot. This pivot must be part of the partition. The pivot is to be chosen randomly from the the values within the partition.
2. Move the pivot out of the way by swapping it with the value at the end of the partition.
3. Go through list starting at the beginning. track the "end" of the smaller partition. This is initially set to being 1 before start index of the partition
4. Every time you come across a value that is smaller than the pivot you advance the "end" of the smaller partition by 1 and swap the value with whatever is there. This will effectively place all values smaller than pivot at the front of the array

## Quick Sort Algorithm

1. if list is small, perform insertion sort. This is the base case
2. if the list is not too small, partition the list using the partitioning algorithm described above. This will split the list into 3 pieces, all values smaller than the pivot, the pivot, values greater than pivot
3. quick sort the piece that is smaller than pivot and the piece that is larger than the pivot.

## Implementation

The implementation of quick sort has 4 components. Each of these are detailed below

### quick sort

This function is similar in nature to the merge sort function. Its job is to provide a simple interface to the user. The actual work is done in the recursive quicksort function

```python
def quick_sort(mylist: list) -> None:
    recursive_quick_sort(mylist, 0, len(mylist) - 1)  # call recursive quicksort
```

### Recursive Quicksort

This is the recursive quick sort algorithm. THRESHOLD is a constant. When a partition's size falls below the THRESHOLD value, insertion sort is performed. This serves as the base case for recursive quick sort.

If the partition size is larger than the threshold, we pick partition the array, returning the location of the pivot. After this, we quick sort the remaining parts of the array.

```python
def recursive_quick_sort(mylist: list, left: int, right: int, THRESHOLD: int = 32) -> None:
    if right - left <= THRESHOLD:
        insertion_sort(mylist, left, right)
    else:
        pivot_position = partition(mylist, left, right)
        recursive_quick_sort(mylist, left, pivot_position - 1, THRESHOLD)
        recursive_quick_sort(mylist, pivot_position + 1, right, THRESHOLD)
```

In Python, THRESHOLD is written as a parameter with a default value of 32 rather than a global constant. Note that the recursive calls pass THRESHOLD along. If they didn't, a caller who asked for a different threshold would only get it for the first call, and every deeper call would quietly go back to the default of 32.

### insertion sort

This is a modified version of the insertion sort algorithm. Instead of sorting the entire list, it sorts a piece of the list as defined by the indices passed to the function

```python
def insertion_sort(mylist: list, left: int, right: int) -> None:
    for i in range(left + 1, right + 1):
        curr = mylist[i]  # store the first number in the unsorted part of
                          # of array into curr
        j = i
        # this loop shifts value within sorted part of array to open a spot for curr
        while j > left and mylist[j - 1] > curr:
            mylist[j] = mylist[j - 1]
            j = j - 1
        mylist[j] = curr
```

### Partitioning Function

This is the fast partitioning algorithm that splits up the array according to a pivot value

```python
import random

def partition(mylist: list, left: int, right: int) -> int:
    # choose a random index between left and right inclusive
    pivot_location = random.randint(left, right)

    # get the pivot
    pivot = mylist[pivot_location]

    # move the pivot out of the way by swapping with
    # last value of partition.  This step is crucial as pivot will
    # end up "moving" if we don't get it out of the way which will
    # lead to inconsistent results.
    mylist[pivot_location] = mylist[right]
    mylist[right] = pivot

    end_of_smaller = left - 1

    # note the loop below does not look at pivot which is in mylist[right]
    for j in range(left, right):
        if mylist[j] <= pivot:
            end_of_smaller += 1
            mylist[end_of_smaller], mylist[j] = mylist[j], mylist[end_of_smaller]

    # restore the pivot
    mylist[end_of_smaller + 1], mylist[right] = mylist[right], mylist[end_of_smaller + 1]

    # and return its location
    return end_of_smaller + 1
```

## Using the Functions and Tracing a Partition

:::info Added for the Python edition
This section shows the functions in use and traces one call to partition.
:::

```python
example = [9, 4, 7, 1, 8, 2, 2, 6]
quick_sort(example)
print(example)          # [1, 2, 2, 4, 6, 7, 8, 9]
```

This list is smaller than THRESHOLD, so `quick_sort` simply runs insertion sort on it. To see what `partition` does, here is a trace of `partition(mylist, 0, 7)` on `[9, 4, 7, 1, 8, 2, 2, 6]`, supposing the random pivot index chosen is 7 (pivot = 6, which is already at the end, so the "move the pivot out of the way" swap changes nothing):

| j | mylist[j] | mylist[j] <= 6? | end_of_smaller | List afterwards |
| --- | --- | --- | --- | --- |
| | | | -1 | `[9, 4, 7, 1, 8, 2, 2, 6]` |
| 0 | 9 | no | -1 | `[9, 4, 7, 1, 8, 2, 2, 6]` |
| 1 | 4 | yes, swap indexes 0 and 1 | 0 | `[4, 9, 7, 1, 8, 2, 2, 6]` |
| 2 | 7 | no | 0 | `[4, 9, 7, 1, 8, 2, 2, 6]` |
| 3 | 1 | yes, swap indexes 1 and 3 | 1 | `[4, 1, 7, 9, 8, 2, 2, 6]` |
| 4 | 8 | no | 1 | `[4, 1, 7, 9, 8, 2, 2, 6]` |
| 5 | 2 | yes, swap indexes 2 and 5 | 2 | `[4, 1, 2, 9, 8, 7, 2, 6]` |
| 6 | 2 | yes, swap indexes 3 and 6 | 3 | `[4, 1, 2, 2, 8, 7, 9, 6]` |

Finally the pivot is restored by swapping index `end_of_smaller + 1 = 4` with index 7, giving `[4, 1, 2, 2, 6, 7, 9, 8]`, and `partition` returns 4. Everything before index 4 is at most 6, everything after it is greater than 6, and the 6 is in its final position.

## Analysis of Quick Sort

:::info Added for the Python edition
This section explains where quick sort's average and worst case run times come from.
:::

Each call to `partition` on a piece of size $n$ looks at every value once, so it is $O(n)$. How long the whole sort takes depends on how evenly the pivots split the list:

- **Good splits.** If the pivot lands near the middle each time, the pieces halve in size, giving the same recurrence as merge sort: $T(n) = 2T(n/2) + cn$, which is $O(n \log n)$.
- **Bad splits.** If the pivot is the smallest or largest value each time, one piece is empty and the other has $n - 1$ values: $T(n) = T(n-1) + cn$, which is $O(n^2)$.

Choosing the pivot *randomly* makes bad splits very unlikely for any input, including already sorted or reverse sorted lists (which are the worst case for a naive version that always uses the first or last value as the pivot). On average the random pivot gives $O(n \log n)$.

Quick sort sorts in place. Its only extra memory is the run-time stack used by the recursion: $O(\log n)$ frames on average, but up to $O(n)$ in the worst case.

## Caution: Duplicates and Python's Recursion Limit

:::info Added for the Python edition
This section points out a weakness of the partition function above that matters a lot in Python, and shows how to fix it.
:::

Look at what `partition` does when many values are equal to the pivot: because the test is `mylist[j] <= pivot`, *all* of them go into the "smaller" piece. In the extreme case, where every value in the list is the same, each partition only removes the pivot itself, which is the bad split described above. The sort becomes $O(n^2)$, and the recursion goes about $n$ levels deep.

In a language like C or C++, where the stack is limited only by memory, this is "only" slow. In Python it is worse: because of the recursion limit, the version above raises `RecursionError` on a list of just a few thousand equal values:

```python
quick_sort([7] * 3000)   # RecursionError: maximum recursion depth exceeded
```

Lists with lots of repeated values (ages, grades, ratings, categories) are common in practice, so this matters. There are two standard fixes, and the version below uses both:

1. **Three-way partitioning** (also known as the Dutch national flag partition) splits the piece into *three* groups: values smaller than the pivot, values equal to the pivot, and values larger than the pivot. The equal values are all in their final position after one pass and are never looked at again. A list of identical values is sorted after a single partition.
2. **Recurse into the smaller piece only, and loop on the larger one.** Since the smaller piece has at most half the values, the recursion can be at most about $\log_2 n$ levels deep, no matter how the pivots fall.

```python
def partition_3way(mylist: list, left: int, right: int) -> tuple[int, int]:
    """Partition mylist[left..right] around a random pivot into three groups.

    Afterwards:
        mylist[left .. lt-1]   < pivot
        mylist[lt .. gt]      == pivot
        mylist[gt+1 .. right]  > pivot
    and (lt, gt) is returned.
    """
    pivot = mylist[random.randint(left, right)]
    lt = left        # next position for a value smaller than the pivot
    i = left         # current value being examined
    gt = right       # next position (from the right) for a value bigger than the pivot
    while i <= gt:
        if mylist[i] < pivot:
            mylist[lt], mylist[i] = mylist[i], mylist[lt]
            lt += 1
            i += 1
        elif mylist[i] > pivot:
            mylist[i], mylist[gt] = mylist[gt], mylist[i]
            gt -= 1  # don't advance i: the value swapped in hasn't been examined yet
        else:
            i += 1
    return lt, gt


def recursive_quick_sort_3way(mylist: list, left: int, right: int, threshold: int = 32) -> None:
    """Sort mylist[left..right] in place using three-way quick sort."""
    while right - left > threshold:
        lt, gt = partition_3way(mylist, left, right)
        # values equal to the pivot (lt..gt) are already in their final place.
        # recurse into the smaller piece and loop on the larger one, so the
        # recursion depth is at most about log2(n)
        if lt - left < right - gt:
            recursive_quick_sort_3way(mylist, left, lt - 1, threshold)
            left = gt + 1
        else:
            recursive_quick_sort_3way(mylist, gt + 1, right, threshold)
            right = lt - 1
    insertion_sort(mylist, left, right)


def quick_sort_3way(mylist: list) -> None:
    """Sort mylist in place. Handles duplicates well; recursion depth O(log n)."""
    recursive_quick_sort_3way(mylist, 0, len(mylist) - 1)
```

This uses the same `insertion_sort(mylist, left, right)` function as above. With it, `quick_sort_3way([7] * 100_000)` finishes after a single partition, and sorting 200,000 random values works even with the recursion limit lowered to 100.

All of the quick sort code on this page is tested in `code/D-Searching-And-Sorting/quick_sort.py`.

## Practice Questions

:::info Added for the Python edition
Try these to check your understanding of quick sort.
:::

1. Trace `partition` on `[3, 8, 2, 5, 1, 4, 7, 6]` with `left = 0`, `right = 7`, assuming the random pivot index chosen is 5 (pivot = 4). Show the list after each swap and the value returned.
2. Why does `partition` swap the pivot to the end of the piece before the loop starts? What could go wrong if it didn't?
3. Suppose the pivot were always `mylist[right]` instead of a random value. What kind of input would make quick sort take $O(n^2)$ time? What would happen in Python for a large input of that kind?
4. Quick sort is not stable. Find a small list of `(key, label)` pairs, compared by key only, where the order of equal keys changes after partitioning.
5. Python's built-in sort is a merge sort variant rather than quick sort. Using the comparison table on the [Sorting](./sorting.md) page, give two reasons why that is a sensible choice for a general-purpose library sort.
