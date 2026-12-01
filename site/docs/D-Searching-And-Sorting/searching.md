---
id: searching
title: "Searching"
sidebar_position: 16
description: "description of linear and binary search"
---

# Searching

Searching is the process of finding particular piece of data (the key) within a data structure. Some data structures will support faster searching by the way that the data is stored and organized.

In this section of the notes we are concerned with how to search a list. In particular we are looking at lists that are array like. For example, Python lists are "array like", as are tuples and arrays from Python's `array` module. A linked list (covered later in these notes) however is not array based so this is not the type of list we are considering in this chapter. What we want are data structures that provide fast random access to any element given its index.

# Linear Search

The linear search algorithm is a pretty standard algorithm that you have probably written at some point in your previous programming courses. You may not have called it linear search, but it is likely that you have written it. Here we will formalize what the function does.

The linear search algorithm is given a list of values and a key. It returns the first index of where the key is found or -1 if the key is not part of the list. We use -1 to indicate the state of not finding the value because 0 is a perfectly valid index into the list.

The code for this is pretty straight forward. Start at the beginning of the list and search until you either find the item or you reach the end of the list.

```python
def linear_search(my_list: list, key) -> int:
    for i in range(0, len(my_list)):
        if my_list[i] == key:
            return i

    return -1
```

### Performance of a linear search

A linear search has a run time of O(n). You saw this analysis in the algorithms analysis part of the notes.

If you were to sort the array and then, perform a linear search (where you would stop when you either find the key or find a value in the list that is bigger than key,) it's not worth it as your overall cost will be more than O(n) (because of sorting first!). Assuming that your key can be found anywhere in the array (i.e. equal chance of being smallest/biggest/second smallest/etc.), finding a value, on average, still requires that you go through half the array, and at the worst case, the entire array. The search part of the process is still, therefore, linear.

### Linear search in Python's built-ins

:::info Added for the Python edition
This section shows the built-in Python operations that perform a linear search for you.
:::

Python lists already have linear search built in. These all go through the list from the front, one element at a time, so they are all $O(n)$:

```python
data = [8, 3, 5, 3, 1]

print(3 in data)        # True   (is the key anywhere in the list?)
print(42 in data)       # False
print(data.index(3))    # 1      (index of the FIRST occurrence)
print(data.count(3))    # 2      (always looks at every element)
data.index(42)          # raises ValueError: 42 is not in list
```

Note the difference in how "not found" is reported: our `linear_search` returns -1, but `list.index` raises a `ValueError`. Be careful with -1 in Python: `my_list[-1]` is a valid expression that gives you the *last* element, so using a returned -1 as an index without checking it first is a silent bug rather than a crash.

If you need to check membership many times, a list is the wrong tool. A `set` or `dict` uses hashing and answers `key in my_set` in $O(1)$ time on average (hash tables are covered later in these notes).

## Binary Search

Binary search is a search that can only be performed on lists that are sorted AND have random access to each of its elements.

Consider two different number guessing games:

In game 1 you are asked to guess a number between the values 1 to 1000. After every guess you are told whether you are correct or incorrect. That is it, no other information other than whether you are right or wrong.

In game 2 you are asked to guess a number between the values 1 to 1000. After every guess you are told that the guess is either correct, too high, or too low.

Which game is it easier to find the correct number?

In the first game, you are only told whether your guess was right or wrong. Thus, any guess that you make can eliminate only one number from consideration. Every other number is still possible. Initially you had 1000 options to choose from. After making a guess, if you are wrong, you have 999 options left to choose from. After two guesses, 998 possibilities. This is linear search. After you look at one element, you eliminate the possibility that the value is there... but it is possible for value to be in every other element.

In the second game, you are told that not only whether the guess is correct or in correct but also whether the value is too high or too low. This allows you to eliminate many more numbers. If you guess 500 as your first guess, then even if the number is not 500, you can immediate either eliminate all numbers bigger than 500 or all numbers smaller than 500. Repeatedly doing this, always guessing at the middle of the remaining valid range will allow you to continue to half the data set with each guess.

This is why the second game is much easier... you are zeroing in on the value you want.

### Preconditions of a binary search

To perform a binary search requires two things:

- the list must be sorted. This allows us to split the array into two pieces, one where the key might be found and the other where the key definitely can't be found.
- the second requirement is the list must allow fast random access (ie be array-like). That is getting to any element of the list takes the same amount of time. In a linked list this is not the case.

### The algorithm

The binary search algorithm goes like this:

- Track the range of possible indexes by storing the first/last index where key may be found
  - initially this is 0 and (length of list) - 1.
- Calculate the mid point index between those first/last indexes
- look at the value at the middle element
  - if we found it we are done
  - if the key is smaller than middle element, then key can only be found between first index and element before middle element. Thus, set last index to middle index - 1.
  - if key is greater than middle element then key can only be found after that middle element, thus set first index to middle index + 1

```python
def binary_search(my_list: list, key) -> int:
    low_index = 0                   # low_index stores lowest index where you might find key
    high_index = len(my_list) - 1   # high_index stores highest index where you might find key
                                    # initially these indexes cover every element in array

    while low_index <= high_index:  # when low_index become bigger than high index, we stop
                                    # because we have eliminated all possiblities
        mid_index = (low_index + high_index) // 2  # be careful here, we need to find mid point
                                                   # this is NOT high_index/2.  That only works
                                                   # when low_index == 0
        if key == my_list[mid_index]:
            return mid_index
        elif key < my_list[mid_index]:
            high_index = mid_index - 1
        else:
            low_index = mid_index + 1

    return -1
```

## Tracing a Binary Search

:::info Added for the Python edition
This section walks through the binary search code step by step on a small example.
:::

Suppose we call `binary_search(data, 19)` with this sorted list:

| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| value | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 |

| Step | low_index | high_index | mid_index | my_list[mid_index] | Result of comparison |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 9 | 4 | 11 | 19 > 11, so low_index = 5 |
| 2 | 5 | 9 | 7 | 19 | found it, return 7 |

Now search for 4, which is not in the list:

| Step | low_index | high_index | mid_index | my_list[mid_index] | Result of comparison |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 9 | 4 | 11 | 4 < 11, so high_index = 3 |
| 2 | 0 | 3 | 1 | 3 | 4 > 3, so low_index = 2 |
| 3 | 2 | 3 | 2 | 5 | 4 < 5, so high_index = 1 |
| 4 | 2 | 1 | | | low_index > high_index, loop ends, return -1 |

Each step halves the number of candidates, so a list of $n$ items needs at most about $\log_2 n + 1$ steps. For a list of 1,000,000 items, that is at most 20 comparisons of the key with a list element, compared to up to 1,000,000 for linear search. Binary search is $O(\log n)$.

:::note

In languages with fixed-size integers (such as C, C++ and Java), `(low + high) / 2` can overflow when the list is huge, so you will often see `low + (high - low) / 2` instead. Python integers never overflow, so `(low_index + high_index) // 2` is always safe in Python. Do remember to use `//` (integer division): `/` gives a float, and a float cannot be used as a list index.

:::

## Recursive Binary Search

:::info Added for the Python edition
This section shows that binary search can also be written recursively, using the ideas from the recursion chapter.
:::

Binary search is naturally recursive: searching a range either finds the key in the middle, or becomes a search of half of the range.

- **Base cases:** the range is empty (`low_index > high_index`), so the key is not there; or the middle element is the key.
- **Recursive case:** search the left half or the right half.

```python
def binary_search_recursive(my_list: list, key,
                            low_index: int = 0, high_index: int | None = None) -> int:
    """Recursive binary search: return an index of key in sorted my_list, or -1.

    Base cases: the range is empty (not found) or the middle element is the key.
    Recursive case: search the half of the range where the key could still be.
    """
    if high_index is None:
        high_index = len(my_list) - 1
    if low_index > high_index:
        return -1
    mid_index = (low_index + high_index) // 2
    if key == my_list[mid_index]:
        return mid_index
    elif key < my_list[mid_index]:
        return binary_search_recursive(my_list, key, low_index, mid_index - 1)
    else:
        return binary_search_recursive(my_list, key, mid_index + 1, high_index)
```

The recursion only goes about $\log_2 n$ levels deep, so Python's recursion limit is never a problem here. Its recurrence is $T(n) = T(n/2) + c$, which is $O(\log n)$. Note that `high_index` defaults to `None` rather than `len(my_list) - 1`, because a default value in Python is evaluated only once, when the function is defined, and cannot refer to another parameter.

## Binary Search with Python's `bisect` Module

:::info Added for the Python edition
This section introduces the standard library module that implements binary search.
:::

Python's standard library includes binary search in the `bisect` module. Instead of returning "found / not found", its functions return the position where the key *would be inserted* to keep the list sorted:

- `bisect_left(a, x)` returns the first index `i` such that `a[i] >= x` (the leftmost place `x` could go).
- `bisect_right(a, x)` (also called `bisect`) returns the first index `i` such that `a[i] > x` (just after any existing copies of `x`).
- `insort(a, x)` inserts `x` into the sorted list `a` at the right place. Finding the position is $O(\log n)$, but inserting into a Python list shifts the later elements, so `insort` is $O(n)$ overall.

```python
from bisect import bisect_left, bisect_right, insort

dups = [1, 2, 2, 2, 2, 3]
print(bisect_left(dups, 2))    # 1
print(bisect_right(dups, 2))   # 5
print(bisect_left(dups, 0))    # 0  (would go at the front)
print(bisect_left(dups, 9))    # 6  (would go at the end)

scores = [50, 70, 90]
insort(scores, 85)
print(scores)                  # [50, 70, 85, 90]
```

With `bisect_left` we can write a binary search that returns -1 when the key is missing, just like ours. Unlike our version, it always returns the index of the *first* occurrence when the key appears more than once:

```python
def binary_search_bisect(my_list: list, key) -> int:
    """Return the index of the first occurrence of key in sorted my_list, or -1."""
    i = bisect_left(my_list, key)
    if i < len(my_list) and my_list[i] == key:
        return i
    return -1


def count_in_range(my_list: list, low, high) -> int:
    """Return how many values v in sorted my_list satisfy low <= v <= high."""
    return bisect_right(my_list, high) - bisect_left(my_list, low)
```

For example, with `data = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]`, `count_in_range(data, 5, 20)` returns `6` (5, 7, 11, 13, 17 and 19) in $O(\log n)$ time, without looking at every element. The `bisect` functions also accept `lo`, `hi` and (since Python 3.10) `key` arguments.

All of the searching code on this page is tested in `code/D-Searching-And-Sorting/searching.py`.

## Summary

:::info Added for the Python edition
This table summarizes the searches on this page.
:::

| Search | Requires sorted data? | Best case | Average / worst case | Python built-in |
| --- | --- | --- | --- | --- |
| Linear search | no | $O(1)$ (key is first) | $O(n)$ | `in`, `list.index` |
| Binary search | yes | $O(1)$ (key is in the middle) | $O(\log n)$ | `bisect.bisect_left` |

## Practice Questions

:::info Added for the Python edition
Try these to check your understanding of searching.
:::

1. Trace `binary_search([1, 4, 6, 8, 10, 15], 15)`. List the values of `low_index`, `high_index` and `mid_index` at each step.
2. What is the largest number of comparisons of the key with a list element that binary search makes on a sorted list of 1000 items? Of 1,000,000 items?
3. Modify `linear_search` to return a list of *all* indexes where the key appears.
4. Write `first_occurrence(my_list, key)` that uses the binary search loop (not `bisect`) but keeps searching to the left after finding the key, so that it returns the index of the first occurrence in a sorted list with duplicates.
5. Why does binary search not make sense on a linked list, even if the linked list is sorted?
