"""Array-based implementations of the Table ADT.

A table stores key-value records with unique keys. This file contains two
simple array (Python list) based tables:

* ``SortedArrayTable``   - records kept sorted by key, binary search via bisect
* ``UnsortedArrayTable`` - records kept in insertion order, linear search

Both support the table operations from the notes: initialize, is_empty,
is_full, insert (which also updates), delete, update, find and enumerate.
"""
from __future__ import annotations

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


class UnsortedArrayTable:
    """A table stored as an unsorted list of [key, value] records.

    Keys only need to support ``==``.  Every operation that looks for a key
    is a linear search, so find/update/delete are O(n).  Inserting a new key
    still needs an O(n) search first (keys must stay unique), then appends
    in amortized O(1).
    """

    def __init__(self, capacity: int | None = None) -> None:
        self._records: list[list[Any]] = []
        self._capacity = capacity

    def __len__(self) -> int:
        return len(self._records)

    def is_empty(self) -> bool:
        return len(self._records) == 0

    def is_full(self) -> bool:
        return self._capacity is not None and len(self._records) >= self._capacity

    def _index_of(self, key: Any) -> int:
        for i, record in enumerate(self._records):
            if record[0] == key:
                return i
        return -1

    def insert(self, key: Any, value: Any) -> None:
        i = self._index_of(key)
        if i != -1:
            self._records[i][1] = value
            return
        if self.is_full():
            raise OverflowError("table is full")
        self._records.append([key, value])

    def update(self, key: Any, value: Any) -> bool:
        i = self._index_of(key)
        if i != -1:
            self._records[i][1] = value
        return i != -1

    def delete(self, key: Any) -> bool:
        """Remove a record. Order does not matter, so we move the last record
        into the hole instead of shifting everything down: O(1) after the
        O(n) search."""
        i = self._index_of(key)
        if i == -1:
            return False
        self._records[i] = self._records[-1]
        self._records.pop()
        return True

    def find(self, key: Any) -> Any | None:
        i = self._index_of(key)
        return self._records[i][1] if i != -1 else None

    def __contains__(self, key: Any) -> bool:
        return self._index_of(key) != -1

    def items(self) -> Iterator[tuple[Any, Any]]:
        return ((k, v) for k, v in self._records)


if __name__ == "__main__":
    table = SortedArrayTable()
    table.insert(42, "Douglas")
    table.insert(7, "Bond")
    table.insert(23, "Jordan")
    table.insert(7, "James Bond")      # key 7 already exists: update
    print(table.find(23))              # Jordan
    print(table.find(99))              # None
    table.delete(42)
    print(list(table.items()))         # [(7, 'James Bond'), (23, 'Jordan')]
    assert list(table.items()) == [(7, "James Bond"), (23, "Jordan")]

    for cls in (SortedArrayTable, UnsortedArrayTable):
        t = cls(capacity=4)
        assert t.is_empty() and not t.is_full() and len(t) == 0
        assert t.find("x") is None
        assert not t.delete("x")
        assert not t.update("x", 1)

        t.insert("cat", 3)
        t.insert("ant", 1)
        t.insert("dog", 4)
        t.insert("bee", 2)
        assert len(t) == 4 and t.is_full() and not t.is_empty()

        t.insert("cat", 30)                      # update, allowed when full
        assert t.find("cat") == 30 and len(t) == 4
        try:
            t.insert("eel", 5)
            raise AssertionError("expected OverflowError")
        except OverflowError:
            pass

        assert t.update("ant", 10) and t.find("ant") == 10
        assert "bee" in t and "eel" not in t
        assert t.delete("bee") and "bee" not in t and len(t) == 3
        assert not t.delete("bee")
        assert sorted(t.items()) == [("ant", 10), ("cat", 30), ("dog", 4)]

    # The sorted table enumerates records in key order.
    s = SortedArrayTable()
    for k in [50, 10, 40, 20, 30, 10]:
        s.insert(k, str(k))
    assert list(s.items()) == [(10, "10"), (20, "20"), (30, "30"), (40, "40"), (50, "50")]
    assert s._keys == sorted(s._keys)
    s.delete(10)
    s.delete(50)
    assert [k for k, _ in s.items()] == [20, 30, 40]
    assert not s.is_full()                       # capacity None: never full

    print(list(s.items()))
    print("simple_table.py: all tests passed")
