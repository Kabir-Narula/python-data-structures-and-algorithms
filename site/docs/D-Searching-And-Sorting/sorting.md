---
id: sorting
title: "Sorting"
sidebar_position: 17
description: "Intro to sorting"
---

# Sorting

Sorting is the process of taking a set of data and creating an ordering based on some criteria. The criteria must allow for items to be compared and used to determine what should come first and second. For example you can sort numbers. But even then, there is an ascending order (smaller numbers come before the bigger ones) or a descending order (bigger numbers come before the smaller ones). For other data, you can still have this kind of ordering. For example for strings, you can have alphabetic ordering ("apple" comes before "banana"). Anything that allows you to compare and say item A comes before item B allows for sorting.

Regardless of what it is that we are basing the sorting on, the algorithms used for sorting are the same. The only difference is the comparison operation. With the comparison all we are doing is asking which item should come first.

In this section of the notes we will cover 5 sorting algorithms.

## Comparisons in Python

:::info Added for the Python edition
This section explains how Python decides which item comes first, which is the only thing a comparison sort needs to know.
:::

All the sorting functions in these notes compare items with `<`, `>`, `<=` or `>=`. In Python, these operators work on any types that define an ordering:

- numbers compare by value (`2 < 10`), and `int` and `float` can be mixed,
- strings compare alphabetically, character by character, by Unicode code point. This means all uppercase letters come before all lowercase letters: `"Zebra" < "apple"` is `True`,
- tuples and lists compare element by element, left to right: `(1, "b") < (1, "c")` is `True`,
- your own classes can be made sortable by defining comparison methods such as `__lt__` (less than).

Mixing types that cannot be compared, such as `[1, "two", 3]`, raises a `TypeError` as soon as the sort tries to compare an `int` to a `str`.

Because the algorithms only use the comparison operators, the same `insertion_sort` or `merge_sort` function works for a list of numbers, a list of strings, or a list of your own objects. This is Python's *duck typing*: the function doesn't care what the items are, only that they can be compared.

## Stability

:::info Added for the Python edition
This section defines stable sorting, a property we will check for every algorithm in this chapter.
:::

A sort is **stable** if items that compare as equal keep the same relative order they had before sorting. This doesn't matter when sorting plain numbers (one 5 looks like any other 5), but it matters a lot when sorting records by one field. For example, suppose a list of students is already in alphabetical order and we sort it by grade. With a stable sort, students with the same grade stay in alphabetical order.

| Algorithm | Stable? |
| --- | --- |
| Bubble sort | yes |
| Selection sort | no (the long-distance swap can jump an item past an equal one) |
| Insertion sort | yes |
| Merge sort | yes, as long as the merge takes from the left piece on ties (`<=`) |
| Quick sort | no |
| Python's `sorted()` / `list.sort()` | yes, guaranteed |

## Sorting with Python's Built-in Functions

:::info Added for the Python edition
This section covers the sorting tools that Python provides and how to use them well.
:::

Python has two built-in ways to sort:

- `my_list.sort()` sorts a list **in place** and returns `None`.
- `sorted(iterable)` returns a **new** sorted list and leaves the original alone. It works on any iterable: lists, tuples, strings, sets, dictionary keys, and so on.

```python
numbers = [5, 2, 9, 1, 5, 6]

result = sorted(numbers)
print(result)                 # [1, 2, 5, 5, 6, 9]
print(numbers)                # [5, 2, 9, 1, 5, 6]

returned = numbers.sort()
print(numbers)                # [1, 2, 5, 5, 6, 9]
print(returned)               # None
```

A very common mistake is writing `numbers = numbers.sort()`, which sorts the list and then replaces it with `None`.

Both functions take two optional keyword arguments:

- `reverse=True` sorts in descending order.
- `key=function` sorts by the value `function(item)` instead of by the item itself. The key function is called exactly once per item.

```python
words = ["banana", "Apple", "cherry", "fig", "date"]
print(sorted(words, key=str.lower))     # ['Apple', 'banana', 'cherry', 'date', 'fig']
print(sorted(words, key=len))           # ['fig', 'date', 'Apple', 'banana', 'cherry']
print(sorted([3, 1, 2], reverse=True))  # [3, 2, 1]
```

In the `key=len` example, `"banana"` and `"cherry"` both have length 6, so their keys tie. Since the sort is stable, they stay in their original order (`"banana"` first). For this particular list, `key=str.lower` happens to give the same order as a plain `sorted(words)`, but the difference shows up elsewhere: `sorted(["b", "C", "a"])` gives `['C', 'a', 'b']` (uppercase first), while `sorted(["b", "C", "a"], key=str.lower)` gives `['a', 'b', 'C']`.

To sort by more than one field, return a tuple from the key function. Tuples compare element by element, so this sorts by the first field and breaks ties with the second. To reverse one numeric field, negate it:

```python
from operator import attrgetter
from typing import NamedTuple


class Student(NamedTuple):
    name: str
    grade: str
    age: int


students = [
    Student("dave", "B", 10),
    Student("jane", "A", 12),
    Student("john", "A", 15),
    Student("emma", "B", 12),
]

# grade ascending, then age ascending
print([s.name for s in sorted(students, key=attrgetter("grade", "age"))])
# ['jane', 'john', 'dave', 'emma']

# grade ascending, then age descending
print([s.name for s in sorted(students, key=lambda s: (s.grade, -s.age))])
# ['john', 'jane', 'emma', 'dave']
```

The `operator` module's `attrgetter` (for object attributes) and `itemgetter` (for indexes or dictionary keys) are fast, readable alternatives to writing a `lambda`. If you have an old-style comparison function that returns a negative, zero or positive number, `functools.cmp_to_key` turns it into a key function.

### What algorithm does Python use?

Both `sorted()` and `list.sort()` use **Timsort**, designed by Tim Peters for Python in 2002. It is a hybrid of merge sort and insertion sort:

- It scans the list for *runs*: stretches that are already in ascending order (or strictly descending, which it reverses).
- Short runs are extended to a minimum length (typically 32 to 64 items) using binary insertion sort. Like the small-partition trick in our quick sort, this uses insertion sort where it is fastest.
- Runs are then merged together, merge sort style. Since Python 3.11, the order in which runs are merged follows the *Powersort* strategy by Munro and Wild.

As a result, Timsort is $O(n \log n)$ in the worst case, stable, and very fast on data that is already partly sorted: on an already sorted list it does only $n - 1$ comparisons, so it is $O(n)$. It needs extra memory for merging (up to about $n/2$ references). Because it is written in C, it is also far faster than any sort we can write in pure Python, so in real programs you should use the built-in sort. The algorithms in this chapter are for understanding how sorting works and what it costs.

The examples in this section are tested in `code/D-Searching-And-Sorting/builtin_sorting.py`.

## Summary of the Sorting Algorithms

:::info Added for the Python edition
This table summarizes the sorting algorithms covered in this chapter.
:::

| Algorithm | Best case | Average case | Worst case | Extra memory | Stable? |
| --- | --- | --- | --- | --- | --- |
| [Bubble sort](./simple_sorts.md) | $O(n^2)$, or $O(n)$ with an early exit | $O(n^2)$ | $O(n^2)$ | $O(1)$ | yes |
| [Selection sort](./simple_sorts.md) | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | no |
| [Insertion sort](./simple_sorts.md) | $O(n)$ (already sorted) | $O(n^2)$ | $O(n^2)$ | $O(1)$ | yes |
| [Merge sort](./merge_sort.md) | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | yes |
| [Quick sort](./quick_sort.md) | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ stack on average | no |
| Timsort (`sorted`, `list.sort`) | $O(n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | yes |

All of these are *comparison sorts*: they only learn about the data by comparing pairs of items. It can be proven that no comparison sort can have a worst case better than $O(n \log n)$, so merge sort and Timsort are as good as it gets, asymptotically.

## Practice Questions

:::info Added for the Python edition
Try these to practise using Python's sorting tools.
:::

1. Given a list of `(name, score)` tuples, sort it by score from highest to lowest, with ties broken alphabetically by name.
2. Sort a list of strings by their last character.
3. Explain the difference between `sorted(my_list)` and `my_list.sort()`. When would you use each?
4. A list of 1,000,000 numbers is already sorted except that one number at the end is out of place. Which algorithm from the table above would sort it fastest? Why?
