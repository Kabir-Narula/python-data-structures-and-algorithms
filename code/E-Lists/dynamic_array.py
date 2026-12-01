"""Array-based list with a growable capacity (List Implementation page).

Covers:
- a DynamicArray that stores items in a fixed-size block and doubles the
  block when it is full (amortised O(1) append),
- O(n) insert/erase in the middle because items must be shifted,
- counting element copies to show why doubling beats growing by a constant,
- how CPython's own list over-allocates (it is a dynamic array too).
"""

from __future__ import annotations

import platform
import sys
from typing import Any, Generic, Iterator, TypeVar

T = TypeVar("T")


class DynamicArray(Generic[T]):
    """A list stored in one contiguous block of ``capacity`` slots.

    ``self._data`` plays the role of a C-style array: it is created with a
    fixed length and never grows by itself. Only ``_grow`` replaces it.
    """

    def __init__(self, capacity: int = 1, grow_by: int | None = None) -> None:
        """Create an empty array.

        grow_by=None doubles the capacity when full (the right way).
        grow_by=k adds k slots when full (shown only for comparison).
        """
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._data: list[Any] = [None] * capacity
        self._size = 0
        self._grow_by = grow_by
        self.copies = 0                  # total items copied by _grow (for analysis)

    @property
    def capacity(self) -> int:
        return len(self._data)

    def __len__(self) -> int:
        return self._size

    def _check_index(self, index: int) -> int:
        if index < 0:
            index += self._size          # allow negative indices like Python lists
        if not 0 <= index < self._size:
            raise IndexError("DynamicArray index out of range")
        return index

    def __getitem__(self, index: int) -> T:
        """O(1): the slot's position is a simple calculation."""
        return self._data[self._check_index(index)]

    def __setitem__(self, index: int, value: T) -> None:
        self._data[self._check_index(index)] = value

    def __iter__(self) -> Iterator[T]:
        for i in range(self._size):
            yield self._data[i]

    def __repr__(self) -> str:
        return f"DynamicArray({list(self)!r})"

    def _grow(self) -> None:
        """Allocate a bigger block and copy every item into it: O(n)."""
        if self._grow_by is None:
            new_capacity = 2 * self.capacity
        else:
            new_capacity = self.capacity + self._grow_by
        new_data: list[Any] = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self.copies += self._size
        self._data = new_data

    def append(self, value: T) -> None:
        """Add to the end: O(1) unless a grow is needed (amortised O(1))."""
        if self._size == self.capacity:
            self._grow()
        self._data[self._size] = value
        self._size += 1

    def pop(self) -> T:
        """Remove and return the last item: O(1)."""
        if self._size == 0:
            raise IndexError("pop from empty DynamicArray")
        self._size -= 1
        value = self._data[self._size]
        self._data[self._size] = None    # drop our reference so it can be freed
        return value

    def insert(self, index: int, value: T) -> None:
        """Insert before ``index``, shifting later items right: O(n)."""
        index = max(0, min(index if index >= 0 else index + self._size, self._size))
        if self._size == self.capacity:
            self._grow()
        for i in range(self._size, index, -1):   # shift from the back
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def erase(self, index: int) -> T:
        """Remove and return the item at ``index``, shifting left: O(n)."""
        index = self._check_index(index)
        value = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._size -= 1
        self._data[self._size] = None
        return value


def cpython_list_capacities(n: int) -> list[tuple[int, int]]:
    """Append n items to a real Python list and record each capacity change.

    Returns (length when it grew, new capacity) pairs. Relies on
    sys.getsizeof, so it is a CPython implementation detail.
    """
    lst: list[int] = []
    empty_size = sys.getsizeof(lst)
    slot = 8 if sys.maxsize > 2**32 else 4     # bytes per reference
    changes = []
    last = 0
    for i in range(n):
        lst.append(i)
        cap = (sys.getsizeof(lst) - empty_size) // slot
        if cap != last:
            changes.append((len(lst), cap))
            last = cap
    return changes


if __name__ == "__main__":
    # --- basic behaviour ---
    arr: DynamicArray[int] = DynamicArray()
    assert len(arr) == 0 and list(arr) == [] and arr.capacity == 1
    for x in range(5):
        arr.append(x)
    assert list(arr) == [0, 1, 2, 3, 4]
    assert arr.capacity == 8                 # 1 -> 2 -> 4 -> 8
    assert arr[0] == 0 and arr[4] == 4 and arr[-1] == 4
    arr[2] = 20
    assert arr[2] == 20
    for bad in (5, -6):
        try:
            arr[bad]
        except IndexError:
            pass
        else:
            raise AssertionError("expected IndexError")

    # --- pop ---
    assert arr.pop() == 4 and len(arr) == 4
    e: DynamicArray[int] = DynamicArray()
    try:
        e.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("expected IndexError")

    # --- insert / erase shift items ---
    arr = DynamicArray()
    for x in [1, 2, 4]:
        arr.append(x)
    arr.insert(2, 3)          # middle
    arr.insert(0, 0)          # front
    arr.insert(len(arr), 5)   # back
    arr.insert(-1, 4.5)       # before the last item, like list.insert
    assert list(arr) == [0, 1, 2, 3, 4, 4.5, 5]
    assert arr.erase(5) == 4.5
    assert arr.erase(0) == 0
    assert arr.erase(-1) == 5
    assert list(arr) == [1, 2, 3, 4]
    e.insert(0, 7)            # insert into an empty array
    assert list(e) == [7]

    # --- compare with Python's list on random operations ---
    import random
    rng = random.Random(0)
    arr, ref = DynamicArray(), []
    for _ in range(3000):
        op = rng.randrange(4)
        if op == 0 or not ref:
            v = rng.randrange(1000)
            arr.append(v); ref.append(v)
        elif op == 1:
            assert arr.pop() == ref.pop()
        elif op == 2:
            i = rng.randrange(-len(ref), len(ref) + 1)
            arr.insert(i, i); ref.insert(i, i)
        else:
            i = rng.randrange(len(ref))
            assert arr.erase(i) == ref.pop(i)
        assert list(arr) == ref and len(arr) == len(ref)

    # --- amortised analysis: doubling copies fewer than 2n items in total ---
    n = 100_000
    doubling = DynamicArray()
    for i in range(n):
        doubling.append(i)
    assert doubling.copies < 2 * n
    print(f"doubling:     {n} appends copied {doubling.copies} items "
          f"({doubling.copies / n:.2f} per append)")

    # growing by a constant copies about n^2 / (2k) items: quadratic
    n_small = 20_000
    constant = DynamicArray(grow_by=100)
    for i in range(n_small):
        constant.append(i)
    assert constant.copies > n_small * n_small // (2 * 100) - n_small
    print(f"grow by 100:  {n_small} appends copied {constant.copies} items "
          f"({constant.copies / n_small:.2f} per append)")

    # --- CPython's list is a dynamic array with ~1.125x over-allocation ---
    if platform.python_implementation() == "CPython" and sys.version_info >= (3, 9):
        changes = cpython_list_capacities(1000)
        for length, cap in changes:
            assert cap == (length + (length >> 3) + 6) & ~3
        assert len(changes) < 60                 # 1000 appends, few reallocations
        print("CPython list capacities:", changes[:10], "...")

    print("All dynamic array tests passed.")
