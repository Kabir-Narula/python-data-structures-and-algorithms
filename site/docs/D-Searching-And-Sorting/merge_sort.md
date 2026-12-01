---
id: merge_sort
title: "Merge Sort"
sidebar_position: 19
description: "description of merge sort"
---

# Merge Sort

The merge sort works on the idea of merging two already sorted lists.

If there existed two already sorted list, merging the two together into a single sorted list can be accomplished in O(n) time where n is the combined length of the two lists.

Thus, if we are able to take our original list, split it into two pieces and then somehow get them into a sorted state, we can then use the merge algorithm to put these two pieces back together.

The algorithm of exactly how we can do this is described below.

## Algorithm:

### Merge algorithm

Understanding the merge algorithm is an important step of understanding how merge sort works.

The algorithm to merge already sorted list works like this

- create an empty merged list
- have a way to "point" at the first element of each of the two list
- compare the values being pointed at and pick the smaller of the two
- copy the smaller to the end of the merged list, and advance the "pointer" of the list that the value came from
- continue until one of the list is completely copied then copy over remainder of the rest of the list

## Merge Sort Algorithm

The merge algorithm is an O(n) algorithm as we pick n items between two lists. However, it depends on having two lists that are already sorted...So we must first get a list into that state.

1. Start with the entire list
2. Split the list into two halfs
3. mergesort each half - this will result in two sorted lists
4. merge them together

Now... the above is clearly a recursive algorithm. The base case for this are lists of size 0 or size 1. If you have an list that is 0 elements it doesn't exist so we don't have to sort it. If a list is 1 element then that list is sorted.

## Animation

[http://cathyatseneca.github.io/DSAnim/web/merge.html](http://cathyatseneca.github.io/DSAnim/web/merge.html)

## Implementation

The implementation of merge sort is split into 3 pieces, each piece is detailed below.

### merge_sort()

This is the merge_sort() function that the program calls. The recursive merge sort has a complicated parameter list, we hide the complexity by writing a function that will make the initial call. We also need a second list to store the merged list. The sorting algorithm creates a temporary list once and passes that into a recursive function to do all the work. The idea here is that we don't want to allocate memory on each merge... instead we can just use one list that stays around for the entire process.

```python
def merge_sort(mylist: list) -> None:
    empty_list = [0] * len(mylist)  # create an empty list for merging.  doing it once
                                    # is more efficient than repeatedly creating it when merging

    recursive_merge_sort(mylist, 0, len(mylist) - 1, empty_list)  # call recursive mergesort
```

### recursive merge sort

The recursive mergesort splits the list into two pieces, mergesorts each piece then merge them together. While we speak about splitting up the list, the reality is that the split is more conceptual than actual. We will use indexes to indicate where one list begins and one list ends. Thus this function is not only given the list but also the indexes to indicate where it begins and ends. The function is also passed an empty list that we pass to merge function. This is done for efficiency.

```python
def recursive_merge_sort(mylist: list, first_index: int, last_index: int, empty_list: list) -> None:
    # recursive merge sort.  the base case occurs when first_index >= last_index
    # that situation will only occur if the portion of the list is size 0 or 1.
    # in either case, do nothing and exit function.

    if first_index < last_index:
        mid_index = (first_index + last_index) // 2
        recursive_merge_sort(mylist, first_index, mid_index, empty_list)
        recursive_merge_sort(mylist, mid_index + 1, last_index, empty_list)
        merge(mylist, first_index, mid_index + 1, last_index, empty_list)
```

### The merge function

The merge function takes two sorted list and merge them together. However, because we are merging together two sorted pieces of a list, rather than being given individual lists, the function must take in indexes to indicating starting/ending points of these lists within the original list

```python
# this function will merge two sorted pieces of an array into a single sorted segment.
# We will refer to the two smaller sorted pieces of lists as a and b.
# These are not true lists but rather pieces of mylist
# list a starts at a_first_index and ends at b_first_index - 1 (inclusive)
# list b starts at b_first_index and ends at b_last_index (inclusive)
# this function will merge them together using empty_list as temporary storage
# once it is merged together, it is copied back into mylist, creating a single
# sorted segment that starts at a_first_index to b_last_index (inclusive)

def merge(mylist: list, a_first_index: int, b_first_index: int, b_last_index: int, empty_list: list) -> None:
    a_ptr = a_first_index  # used to track value from a
    b_ptr = b_first_index
    empty_list_index = a_ptr

    while (a_ptr < b_first_index) and (b_ptr <= b_last_index):
        if mylist[a_ptr] <= mylist[b_ptr]:
            empty_list[empty_list_index] = mylist[a_ptr]
            empty_list_index += 1
            a_ptr += 1
        else:
            empty_list[empty_list_index] = mylist[b_ptr]
            empty_list_index += 1
            b_ptr += 1

    while a_ptr < b_first_index:
        empty_list[empty_list_index] = mylist[a_ptr]
        empty_list_index += 1
        a_ptr += 1

    while b_ptr <= b_last_index:
        empty_list[empty_list_index] = mylist[b_ptr]
        empty_list_index += 1
        b_ptr += 1

    for i in range(a_first_index, b_last_index + 1):
        mylist[i] = empty_list[i]
```

### Why `<=` in the merge?

:::info Added for the Python edition
This section explains how one comparison operator makes merge sort stable.
:::

The comparison `mylist[a_ptr] <= mylist[b_ptr]` uses `<=` on purpose. When the two values are equal, the value from list a (the left piece) is copied first. Since everything in list a came before everything in list b in the original list, equal values keep their original order, which makes merge sort **stable**. Using `<` here would still sort correctly, but equal values could end up swapped.

## Using the Functions

:::info Added for the Python edition
This section shows the functions in use and traces the order in which merge sort works.
:::

```python
example = [38, 27, 43, 3, 9, 82, 10]
merge_sort(example)
print(example)          # [3, 9, 10, 27, 38, 43, 82]
```

Here is how the list is split and merged. Splitting happens on the way down the recursion, and merging happens on the way back up:

```text
split:   [38, 27, 43, 3, 9, 82, 10]
         [38, 27, 43, 3]          [9, 82, 10]
         [38, 27]  [43, 3]        [9, 82]  [10]
         [38] [27] [43] [3]       [9] [82] [10]

merge:   [27, 38]  [3, 43]        [9, 82]  [10]
         [3, 27, 38, 43]          [9, 10, 82]
         [3, 9, 10, 27, 38, 43, 82]
```

Because `mid_index = (first_index + last_index) // 2`, the left piece gets the extra element when a piece has an odd length, as in the first split above (indexes 0 to 3 on the left, 4 to 6 on the right).

## Analysis of Merge Sort

:::info Added for the Python edition
This section analyses merge sort's run time, memory and recursion depth.
:::

Let $T(n)$ be the time to merge sort $n$ items. Sorting the two halves takes $2T(n/2)$, and merging them takes time proportional to $n$, so:

$$
T(n) = 2T(n/2) + cn, \qquad T(1) = c
$$

One way to solve this is to look at the levels of recursion. At the top level there is one merge of $n$ items. At the next level there are two merges of $n/2$ items each, which is still $n$ items in total. Every level merges a total of $n$ items, and since the size halves at each level, there are about $\log_2 n$ levels. So the total work is $cn \log_2 n$, and merge sort is $O(n \log n)$.

Unlike the simple sorts and quick sort, this is the same for every input: best, average and worst cases are all $O(n \log n)$.

- **Memory:** `empty_list` holds $n$ items, so merge sort uses $O(n)$ extra memory. This is its main disadvantage compared with quick sort.
- **Recursion depth:** the recursion goes only about $\log_2 n$ levels deep (about 17 for 100,000 items), so Python's recursion limit of 1000 is never a problem for merge sort.

## A Shorter (but Hungrier) Python Version

:::info Added for the Python edition
This section shows a shorter merge sort that is common in Python, and explains its trade-off.
:::

You will often see merge sort written in Python using slicing, with a merge function that builds and returns a new list:

```python
def merge_sorted_lists(a: list, b: list) -> list:
    """Merge two already sorted lists into a new sorted list in O(len(a) + len(b))."""
    merged = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:          # <= takes from a first on ties, keeping the sort stable
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])          # at most one of these two still has values left
    merged.extend(b[j:])
    return merged


def merge_sort_simple(values: list) -> list:
    """Return a new sorted list. Short and clear, but slicing copies the data."""
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort_simple(values[:mid])
    right = merge_sort_simple(values[mid:])
    return merge_sorted_lists(left, right)
```

```python
print(merge_sorted_lists([1, 4, 9], [2, 3, 10, 11]))  # [1, 2, 3, 4, 9, 10, 11]
print(merge_sort_simple([38, 27, 43, 3, 9, 82, 10]))   # [3, 9, 10, 27, 38, 43, 82]
```

This version is easier to read and is still $O(n \log n)$, but every slice like `values[:mid]` copies part of the list, and every merge creates a new list. It allocates new memory at every level of the recursion, which is exactly what the notes' version avoids by creating `empty_list` once and passing indexes around. The notes' version also sorts in place, like `list.sort()`, while this one returns a new list, like `sorted()`.

The standard library also has `heapq.merge(a, b)`, which lazily merges any number of sorted iterables.

All of the code on this page is tested in `code/D-Searching-And-Sorting/merge_sort.py`, including a check that merge sort is stable.

## Practice Questions

:::info Added for the Python edition
Try these to check your understanding of merge sort.
:::

1. Draw the split and merge diagram (like the one above) for `[5, 1, 4, 2, 8, 3]`.
2. In `merge`, why do we need *both* of the loops that copy over the rest of list a and list b, when at most one of them will do anything?
3. Change `merge` so that the sort is in descending order.
4. Merge sort's best case is $O(n \log n)$, but insertion sort's best case is $O(n)$. Modify `recursive_merge_sort` to skip the `merge` call when the two halves are already in order (that is, when `mylist[mid_index] <= mylist[mid_index + 1]`). What does this do to the best case?
5. Write a function that counts the number of *inversions* in a list (pairs `i < j` with `values[i] > values[j]`) in $O(n \log n)$ time by modifying merge sort.
