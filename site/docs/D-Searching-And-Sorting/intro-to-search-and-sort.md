---
id: intro-to-search-and-sort
title: "Searching and Sorting"
sidebar_position: 15
description: "An introduction to Searching and Sorting"
---

# Searching and Sorting

## Introduction

Searching is the process of finding particular piece of data (the key) within a data structure. Sorting is the process of taking a set of data and creating an ordering based on some criteria. In this section of the notes, we will be looking at sorting a list of data which will help support certain methods of searching for data within the list.

:::caution

In this section of the notes, we will be refering to the data structure we are searching and sorting as a "list". With some of these algorithms, we specifically require the list to be array based/like as those algorithms require you to have *fast random access* to any element given its index. For simplicity, you can assume that the list we are talking about is array based/like.

Types of lists that are "array based/like":

- Python lists.
- Python tuples, strings and `range` objects (for searching, since these cannot be changed)
- arrays from Python's `array` module (`array.array`)

List that are not "array based/like":

- linked lists (covered later in these notes)
- `collections.deque` from the Python standard library. It is fast at both ends, but getting an element from the middle by index takes $O(n)$ time.

:::

Python provides a number of built-in functions to perform searching and sorting. However, a programmer should know how these functions work, not just be able to call them.

This section of the notes will look at 2 different searching, and 5 different sorting algorithms. A 6th sorting algorithm will be presented later in the course.

## Python's Built-in Tools at a Glance

:::info Added for the Python edition
This table shows which built-in Python features correspond to the algorithms in this section.
:::

| Task | Built-in Python tool | Algorithm used | Covered in these notes |
| --- | --- | --- | --- |
| Is a value in a list? | `key in my_list` | linear search, $O(n)$ | [Searching](./searching.md) |
| Where is a value in a list? | `my_list.index(key)` (raises `ValueError` if missing) | linear search, $O(n)$ | [Searching](./searching.md) |
| Find a value in a *sorted* list | `bisect.bisect_left(my_list, key)` | binary search, $O(\log n)$ | [Searching](./searching.md) |
| Sort a list in place | `my_list.sort()` | Timsort, $O(n \log n)$ | [Sorting](./sorting.md) |
| Get a sorted copy of any iterable | `sorted(iterable)` | Timsort, $O(n \log n)$ | [Sorting](./sorting.md) |

It is tempting to always reach for these, and in real programs you usually should. But knowing how the underlying algorithms work tells you *why* `in` is slow on a big list, why binary search only works on sorted data, and what "stable" means when you sort records.
