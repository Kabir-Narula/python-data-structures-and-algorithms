---
id: intro-to-lists
title: "Lists"
sidebar_position: 21
description: "An introduction to Lists"
---

# Lists

A list is an **sequence of values**. It may have properties such as being sorted/unsorted, having duplicate values or being unique. The most important part about list structures is that the data has an ordering (which is not the same as being sorted). Ordering simply means that there is an idea that there is a "first" item, a "second" item and so on. The position within the list where a piece of data is stored may be as important a piece of information as the data itself.

It should be noted at this point that the list we are speaking of here is not the same as a list in Python or a list from the C++ STL. A list here is much more general.

Lists typically have a subset of the following operations:

- initialize
- add an item to the list
- remove an item from the list
- search
- sort
- iterate through all items
- and more...

A list may implement only a subset of the above functionality. The description of a list is very general and it can be implemented in a number of different ways.

Two general implementation methods are the array method or the linked list method. We will look at each in turn.

## The list operations in Python

:::info Added for the Python edition
This section maps the general list operations to the tools Python gives you.
:::

Python's built-in `list` is one particular implementation of the general list idea (an array-based one, see [List Implementation](./list-implementation.md)). The table below shows how each general operation is spelled in Python and how long it takes on a built-in `list` of $n$ items.

| General operation | Python `list` | Time |
|---|---|---|
| initialize | `values = []` or `values = [3, 1, 2]` | $O(1)$ / $O(n)$ |
| add an item at the end | `values.append(x)` | $O(1)$ amortised |
| add an item at position `i` | `values.insert(i, x)` | $O(n)$ |
| remove the last item | `values.pop()` | $O(1)$ |
| remove the item at position `i` | `values.pop(i)` or `del values[i]` | $O(n)$ |
| search (unsorted) | `x in values`, `values.index(x)` | $O(n)$ |
| search (sorted) | `bisect.bisect_left(values, x)` | $O(\log n)$ |
| sort | `values.sort()` or `sorted(values)` | $O(n \log n)$ |
| iterate through all items | `for x in values:` | $O(n)$ |
| access by position | `values[i]` | $O(1)$ |

Other "list-like" containers in the standard library include `collections.deque` (fast adds and removes at *both* ends) and `array.array` (a compact array of numbers of a single type).
