---
id: simpletables
title: "A Simple Implementation"
sidebar_position: 31
description: "simple table implementations"
---

# A Simple Implementation

Like lists, a ***table*** is an abstract data type. That is, it describes what it is but not how to implement one. The underlying data structure needed to create a table can vary widely from arrays sorted by keys to hash tables and even trees.

A simple implementation is to simply use an array sorted by keys.

### Insertion/Update

To add to this table, we must first find the spot where the item will go. This can be done by modifying a binary search algorithm. Once the location is found, if a record with the same key is not already in the table, we will need to shift every item over to make room for the new record. If a record with a matching key already exists, the old record can be replaced with the new.

The run time for performing the search is O(log n). If the record already exists, and we are just updating it, the run time would be O(log n). However, inserting a brand new record with a different key will require shifting on average 50% of the list, and thus we are looking at a run time of O(n) for that operation.

### Remove

To remove a record, we can start with a binary search algorithm to find the record according to the key. If such a record exists, removal will involve shifting the records down.

The run time for search is O(log n). However to remove, we must shift all the records down. This process is O(n). Thus the remove operation is O(n)

### Search

As the array is sorted by key, all searching can be done using a binary search. This has a run time of O(log n)

## Drawbacks

This implementation clearly has a lot of drawbacks. While the search() function has an acceptable run time of $log n$, the other functions are generally slow. The only part that is fast is search. Ideally it would be faster than this.

## Python implementation

:::info Added for the Python edition
This section gives a complete, tested Python version of the sorted array table described above.
:::

Python's standard library already has the "modified binary search" that insertion needs: [`bisect.bisect_left(a, x)`](https://docs.python.org/3/library/bisect.html) returns the index where `x` would have to be inserted into the sorted list `a` to keep it sorted. If `x` is already in the list, that index is the position of `x`. So one call tells us both whether the key exists and where it belongs.

The table below keeps the keys and the values in two parallel lists, so `bisect` can search the keys directly. `list.insert(i, x)` and `del a[i]` do the shifting for us, but they still move every record after position `i`, which is why insert and remove are O(n).

```python
from bisect import bisect_left
from typing import Any, Iterator


class SortedArrayTable:
    """A table stored as two parallel Python lists sorted by key.

    Keys must be mutually comparable with ``<`` (e.g. all ints or all strs).
    Keeping the keys in their own list lets ``bisect`` search them directly.
    """

    def __init__(self, capacity: int | None = None) -> None:
        """Create an empty table. ``capacity=None`` means "never full"."""
        self._keys: list[Any] = []
        self._values: list[Any] = []
        self._capacity = capacity

    def __len__(self) -> int:
        return len(self._keys)

    def is_empty(self) -> bool:
        return len(self._keys) == 0

    def is_full(self) -> bool:
        return self._capacity is not None and len(self._keys) >= self._capacity

    def _locate(self, key: Any) -> tuple[int, bool]:
        """Binary search: return (index, found).

        If the key is not in the table, index is the spot where it would
        have to be inserted to keep the keys sorted.  O(log n).
        """
        i = bisect_left(self._keys, key)
        found = i < len(self._keys) and self._keys[i] == key
        return i, found

    def insert(self, key: Any, value: Any) -> None:
        """Add a record, or replace the value if the key already exists.

        Updating an existing key is O(log n).  Adding a new key is O(n)
        because ``list.insert`` shifts every record after the insertion point.
        """
        i, found = self._locate(key)
        if found:
            self._values[i] = value
            return
        if self.is_full():
            raise OverflowError("table is full")
        self._keys.insert(i, key)      # shifts records right: O(n)
        self._values.insert(i, value)

    def update(self, key: Any, value: Any) -> bool:
        """Change the value of an existing record. Return False if absent."""
        i, found = self._locate(key)
        if found:
            self._values[i] = value
        return found

    def delete(self, key: Any) -> bool:
        """Remove the record with this key. Return False if absent.  O(n)."""
        i, found = self._locate(key)
        if found:
            del self._keys[i]          # shifts records left: O(n)
            del self._values[i]
        return found

    def find(self, key: Any) -> Any | None:
        """Return the value stored with key, or None if absent.  O(log n)."""
        i, found = self._locate(key)
        return self._values[i] if found else None

    def __contains__(self, key: Any) -> bool:
        return self._locate(key)[1]

    def items(self) -> Iterator[tuple[Any, Any]]:
        """Enumerate all records in key order.  O(n)."""
        return zip(self._keys, self._values)
```

Usage:

```python
table = SortedArrayTable()
table.insert(42, "Douglas")
table.insert(7, "Bond")
table.insert(23, "Jordan")
table.insert(7, "James Bond")      # key 7 already exists: update
print(table.find(23))              # Jordan
print(table.find(99))              # None
table.delete(42)
print(list(table.items()))         # [(7, 'James Bond'), (23, 'Jordan')]
```

Output:

```text
Jordan
None
[(7, 'James Bond'), (23, 'Jordan')]
```

The file `code/F-Tables/simple_table.py` also contains an `UnsortedArrayTable`, which appends new records to the end of the list and uses linear search.

### Sorted vs. unsorted array

| Operation | Sorted array | Unsorted array |
|---|---|---|
| search | O(log n) (binary search) | O(n) (linear search) |
| update existing key | O(log n) | O(n) |
| insert new key | O(n) (shift records over) | O(n) (search to make sure the key is new, then append in O(1)) |
| remove | O(n) (shift records down) | O(n) (search, then move the last record into the hole in O(1)) |
| enumerate in key order | O(n) | O(n log n) (must sort first) |

Neither version gets every operation below O(n). A hash table (next pages) makes search, insert and remove O(1) on average. A balanced binary search tree, such as Python's third-party `sortedcontainers.SortedDict`, gives O(log n) for every operation and keeps the keys in order.

### Practice questions

1. Starting from an empty `SortedArrayTable`, keys 50, 10, 40, 20, 30 are inserted in that order. How many existing records are shifted in total?
2. Why does `_locate` need the check `i < len(self._keys)` before comparing `self._keys[i] == key`?
3. A table has 1,000,000 records and does about 1,000 searches for every insertion. Would you prefer a sorted or an unsorted array? What if it did 1,000 insertions for every search?

:::tip Answers
1. 0 + 1 + 1 + 2 + 2 = 6 (10 shifts 50; 40 shifts 50; 20 shifts 40 and 50; 30 shifts 40 and 50).
2. If the key is larger than every key in the table, `bisect_left` returns `len(self._keys)`, and indexing there would raise `IndexError`.
3. Mostly searches: sorted (O(log n) searches). Mostly inserts: both are O(n) per insert because the unsorted table still has to check the key is new, but if keys are known to be new (or duplicates don't matter) the unsorted table's appends are O(1). Either way, a hash table is usually the better choice.
:::
