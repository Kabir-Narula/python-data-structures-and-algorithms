---
id: list-implementation
title: "List Implementation"
sidebar_position: 23
description: "This portion of notes deals with the differences between array and linked list based implementations of lists."
---

# List Implementation

There are two typical ways to implement a list. The first is to use an array like data structure, the second is to use a linked list data structure (more on this below). The python builtin list structure is array based, while the C++ STL list is linked list based.

There are advantages and disadvantages to each implementations. Depending on the use case, there may be advantages with one implementation vs another.

## Array based Implementation

### Advantages

- items are stored in memory consecutively and you can have direct access to any particular item through the use of its index in constant time.
- When sorted, the list can be searched using binary search, providing a speedy search through large data sets.

### Drawbacks

- space is often wasted as arrays are typically created bigger than needed.
- Insertion into anywhere other than the very end of the array is an expensive operation as it requires the shifting of all values from the point of insertion to the end of the array.
- Removal of any value anywhere other than the very last item is also expensive as it also requires a shift in all items from the point of removal to the very end of the list.
- growing the array can be amortized (average out the linear cost of single grow() spread out over all list operations) to $O(1)$, but when it does occur, that one single call to grow at that moment is linear, this may need to be considered if list is used in an application that has latency restrictions.

## Linked list Implementation

### Advantages

A linked list is an implementation that stores data in nodes. These nodes are linked together one after another.

![](./images/basicslist.png)

- Linked lists are very easy to grow and shrink as nodes only exist if there is data stored in them. When you grow the linked list, old nodes do not need to be duplicated as part of the grow process.
- Nodes are only created if there is data to store. No need to preallocate extra space
- Data is not stored in consecutive memory locations so a large block of contiguous memory is not required even for storing large amounts of data.
- Both insertion and removal of any node in the list (assuming that the position of the insertion/removal is known) can be very efficient and runs in constant, O(1) time as it would only require a change of a few pointers. Exactly how long it takes depends on the type of linked list and the exact operations being performed. The key however is that when values are added or removed from a linked list, other values in the list are not moved around.

### Drawbacks

- Each piece of data requires the storage of at least one extra pointer. When an array is full, it uses less memory than a linked list of the same size. Furthermore, if the data being stored in each node doesn't require much memory, then the pointer cost relative to the data stored can be significant. For example, an integer takes just as much room to store as a pointer. If you have a singly linked list of integers, the storage of each piece of data is double that of storing it into an array. Thus any array that is more than 50% full is storing more integers with same amount of storage as a singly linked list with the same amount of data.
- A linked list cannot be searched using binary search as direct access to nodes are not available.
- Data is not necessarily stored consecutively, this will mean that hardware advantages such as [caching](https://en.algorithmica.org/hpc/cpu-cache/) won't apply. If your program requires you to do something with all the data in the list, this can have significant impact on performance.

## Memory Requirements

To implement a list using arrays, we allocate more space than is necessary. The array is used until it is full. Once an array is full, either all new insertions fail until an item is removed or the array must be reallocated. The reallocation typically involves creating a larger array, copying over the old data, and making this the array. In order to amortize the cost of the grow operation over many list operations, implement the grow() by doubling the size of the array.

:::caution

Growing an array can be an expensive operation which may require the duplication of all n elements of the array. Growing by some constant number of elements ensures poor performance. Always double.

:::

To implement a list using a linked list like structure, each value is put into its own data node. Each node in the list is then linked with the next node by storing the address of the next node in the list. The memory usage in this case is at least one extra pointer for each piece of data. However, nodes are created on an as needed basis. There are never have unused nodes. Thus, the amount of memory used to store data in a linked list structure is typically lower than an array until the array is nearly full.

:::info Added for the Python edition
In Python every list slot and every node attribute holds a *reference* (8 bytes on a 64-bit machine), and the items themselves are separate objects. A node object also carries per-object overhead, so a Python linked list uses several times more memory than a built-in `list` holding the same items. You can measure this with `sys.getsizeof`, and shrink nodes by declaring `__slots__ = ("data", "next", "prev")` in the node class.
:::

## A dynamic array in Python

:::info Added for the Python edition
A complete array-based list that grows by doubling, plus a look at how Python's own `list` does the same thing.
:::

The class below stores its items in a block of fixed length (`self._data`). A Python list created as `[None] * capacity` stands in for a C-style array here: we never call `append` on it, so its length only changes when `_grow` replaces it with a bigger block. `_size` tracks how many slots are actually in use.

```python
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
```

Usage:

```python
arr = DynamicArray()
for x in range(5):
    arr.append(x)
print(arr, arr.capacity)    # DynamicArray([0, 1, 2, 3, 4]) 8   (1 -> 2 -> 4 -> 8)
arr.insert(0, -1)           # shifts all 5 items right
print(arr.erase(3))         # 2   (shifts the items after it left)
print(arr.pop(), len(arr))  # 4 4
```

### Why doubling gives amortised $O(1)$ appends

When the array grows from capacity $c$ to $2c$, it copies $c$ items. Starting from capacity 1, the grows during $n$ appends copy $1 + 2 + 4 + \dots + 2^k$ items, where $2^k < n$. That sum is less than $2n$, so the total work for $n$ appends is $O(n)$, which is $O(1)$ per append on average.

If the array instead grows by a constant $k$ slots, the copies are $k + 2k + 3k + \dots$, roughly $\frac{n^2}{2k}$ items in total. That is $O(n)$ per append on average, no matter how big $k$ is. The tested file counts the copies:

| Strategy | Appends | Items copied | Copies per append |
|---|---|---|---|
| double the capacity | 100,000 | 131,071 | 1.31 |
| add 100 slots | 20,000 | 1,990,200 | 99.51 |

### Python's `list` is a dynamic array

CPython's built-in `list` is implemented exactly this way: a block of references with some spare room at the end. `append` is amortised $O(1)$. `insert(0, x)` and `pop(0)` are $O(n)$ because every other reference must shift. You can watch the spare room appear with `sys.getsizeof`:

```python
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


print(cpython_list_capacities(100))
# [(1, 4), (5, 8), (9, 16), (17, 24), (25, 32), (33, 40), (41, 52), (53, 64), (65, 76), (77, 92), (93, 108)]
```

Read each pair as "when the list reached this length, its capacity jumped to this many slots". CPython (3.9 and later) picks the new capacity as roughly $n + n/8 + 6$, rounded down to a multiple of 4, so it grows by about 12.5% each time instead of doubling. That still gives amortised $O(1)$ appends: any growth by a constant *factor* greater than 1 works, because the copy costs form a geometric series. A smaller factor wastes less memory but grows more often. What never works is growing by a constant *number* of slots, as the caution above says.

### Summary: array vs linked list

| Operation | Array (Python `list`) | Doubly linked list |
|---|---|---|
| access item `i` | $O(1)$ | $O(n)$ |
| add/remove at the back | $O(1)$ amortised | $O(1)$ |
| add/remove at the front | $O(n)$ | $O(1)$ |
| add/remove at a known position | $O(n)$ | $O(1)$ |
| search (unsorted) | $O(n)$ | $O(n)$ |
| search (sorted) | $O(\log n)$ with `bisect` | $O(n)$ |
| extra memory | unused spare slots | 2 references per item, plus a node object each |

The complete, tested code is in `code/E-Lists/dynamic_array.py`.

### Practice questions

1. Add a `shrink` step to `pop`: when the array is only a quarter full, halve its capacity. Why shrink at one quarter rather than one half? (Hint: think about alternating `append` and `pop` right at the boundary.)
2. Starting from capacity 1, how many times does `_grow` run during 1000 appends with doubling? How many with `grow_by=10`?
3. Python's `list.pop(0)` is $O(n)$. Which standard library container should you use for a queue instead, and why?
4. Write `__contains__` for `DynamicArray`. What is its run time?
