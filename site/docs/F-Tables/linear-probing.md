---
id: linear-probing
title: "Linear Probing"
sidebar_position: 34
description: "description of linear probing collision resolution method"
---

# Linear Probing

Chaining essentially makes use of a second dimension to handle collisions. Chaining is an example of a **closed addressing**. With closed addressing collision resolution methods use the hash function to specify the exact index of where the item is found. We may have multiple items at the index but you are looking at just that one index.

This is not the case for linear probing. Linear Probing only allows one item at each element. There is no second dimension to look. Linear probing is an example of open addressing. Open addressing collision resolution methods allow an item to be placed at a different spot other than what the hash function dictates. Aside from linear probing, other open addressing methods include quadratic probing and double hashing.

With hash tables where collision resolution is handled via open addressing, each record actually has a set of hash indexes where they can go. If the first location at the first hash index is occupied, it goes to the second, if that is occupied it goes to the third etc. The way this set of hash indexes is calculated depends on the probing method used (and in implementation we may not actually generate the full set but simply apply the probing algorithm to determine where the "next" spot should be).

Linear probing is the simplest method of defining "next" index for open address hash tables. Suppose hash(k) = i, then the next index is simply i+1, i+2, i+3, etc. You should also treat the entire table as if its round (front of array follows the back). Suppose that m represents the number of slots in the table, We can thus describe our probing sequence as: $\{ hash(k), (hash(k)+1)\%m, (hash(k)+2) \% m, (hash(k)+3)\%m, \dots \}$

## Method 1:

### Insertion

The insertion algorithm is as follows:

- use hash function to find index for a record
- If that spot is already in use, we use next available spot in a "higher" index.
- Treat the hash table as if it is round, if you hit the end of the hash table, go back to the front

Each contiguous group of records (groups of record in adjacent indices without any empty spots) in the table is called a cluster.

### Searching

The search algorithm is as follows:

- use hash function to find index of where an item should be.
- If it isn't there search records that records after that hash location (remember to treat table as circular) until either it found, or until an empty record is found. If there is an empty spot in the table before record is found, it means that the record is not there.
- NOTE: it is important not to search the whole array till you get back to the starting index. As soon as you see an empty spot, your search needs to stop. If you don't, your search will be incredibly slow

### Removal

The removal algorithm is a bit trickier because after an object is removed, records in same cluster with a higher index than the removed object has to be adjusted. Otherwise the empty spot left by the removal will cause valid searches to fail.

The algorithm is as follows:

- find record and remove it making the spot empty
- For all records that follow it in the cluster, do the following:
  
  - determine the hash index of the record
  - determine if empty spot is between current location of record and the hash index.
  - move record to empty spot if it is, the record's location is now the empty spot.

### Example:

Suppose we the following 7 keys and their associated hash indices. Let us then insert these 5 keys from k1 to k5 in that order.

| Key | Hash Index |
|---|---|
| k1 | 8 |
| k2 | 7 |
| k3 | 9 |
| k4 | 1 |
| k5 | 8 |
| k6 | 9 |
| k7 | 8 |

***Insert keys k1 to k4***

All four keys have the different hash indexes and thus, no collisions occur, they are simply placed in their hash position.

![](./images/inline-335c838f0c.png)

***Insert k5***. probe sequence of k5 is $\{ (8+0)\%10, (8+1)\%10 , (8+2)\%10, (8+3)\%10, (8+4)\%10, (8+5)\%10, \dots \} = \{8, 9, 0, 1, 2, 3 \dots \}$. Thus, we place k5 into index 0 because 8 and 9 are both occupied

![](./images/inline-efd25d76ca.png)

Suppose we then decided to do a ***search for k6***. k6 does not exist, so the question is when can we stop. k6's probe sequence is: $\{ (9+0)\%10, (9+1)\%10 , (9+2)\%10, (9+3)\%10, (9+4)\%10, (9+5)\%10, \dots \} = \{9, 0, 1, 2, 3, 4 \dots \}$. We begin looking at the first probe index 9. We proceed until we get to index 2. Since index 2 is empty, we can stop searching

![](./images/inline-a1a847d827.png)

***Search for k5***. If we were to search for something that is there, this is what would happen. Probe sequence for k5 is $\{8, 9, 0, 1, 2, 3 \dots \}$. Thus, we would start search at 8, we would look at indices 8, 9 and 0. At index 0 we find k5 so we stop

![](./images/inline-39cd61beb7.png)

Now, lets remove a node.

A ***cluster*** is a group of records without any empty spots. Thus, any search begins with a hashindex within a cluster searches to the end of the cluster.

Currently there is one big cluster from index 7 to index 1 inclusive.

Suppose we ***removed k3.*** If we did this, our one big cluster would be split into two smaller clusters. This is actually a good thing as search stops on first empty spot. So the only question really is whether each record in the group that follows the removed records are in the correct cluster (the groups before the removed record is always in the correct spot.

![](./images/hashlp6.png)

So we go through the remaining records in the cluster and use the hashindex of each key to determine if its in the correct cluster. If it is in the wrong cluster we move it.

Continuing with example, we look at k5. k5 should actually go in 8, so the record is in the wrong side of the empty spot, so what we do is move the record into the empty spot, make k5's spot the empty spot and continue.

![](./images/hashlp7.png)

We test k4 and its in the correct side of the empty spot so we leave it alone

![](./images/hashlp8.png)

We finish processing the records within the cluster so we are done.

### Python implementation of Method 1

:::info Added for the Python edition
This section implements Method 1 (linear probing with the removal algorithm above) and checks it against the example.
:::

Each slot holds either `None` (empty) or a `(key, value)` tuple. The trickiest line is the test in `remove` that decides whether a record is "on the wrong side of the empty spot". A record whose hash index is `home` and which currently sits at `curr` was placed by probing `home, home+1, ..., curr` (going around the circle). If the empty spot is somewhere in that range, a search for the record would now stop at the empty spot before reaching it, so the record must be moved. Measuring every position by how far it is from `home` going forward, `(position - home) % m`, turns the circular "is it between" question into a simple comparison of two numbers.

```python
from __future__ import annotations

from typing import Any, Callable, Hashable, Iterator

Record = tuple[Hashable, Any]


class LinearProbingTable:
    """Open addressing hash table with linear probing and shift-back removal.

    Parameters
    ----------
    capacity:  number of slots (m).
    hash_fn:   function key -> int (defaults to built-in ``hash``).
    max_load:  grow (double + rehash) before the load factor would exceed
               this.  ``None`` = fixed size; inserting into a full table
               then raises ``OverflowError``.
    """

    def __init__(
        self,
        capacity: int = 8,
        hash_fn: Callable[[Hashable], int] = hash,
        max_load: float | None = 0.5,
    ) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._slots: list[Record | None] = [None] * capacity
        self._hash_fn = hash_fn
        self._max_load = max_load
        self._size = 0

    def _home(self, key: Hashable) -> int:
        """The record's hash index (first spot in its probe sequence)."""
        return self._hash_fn(key) % len(self._slots)

    def __len__(self) -> int:
        return self._size

    def _find_slot(self, key: Hashable) -> tuple[int, bool]:
        """Probe for key.  Return (index, found).

        If not found, index is the first empty slot on the probe path
        (or -1 if the table is completely full).  Stops at the first empty
        slot: we never scan the whole array unless it is full.
        """
        m = len(self._slots)
        i = self._home(key)
        for _ in range(m):
            record = self._slots[i]
            if record is None:
                return i, False
            if record[0] == key:
                return i, True
            i = (i + 1) % m                 # treat the table as circular
        return -1, False

    def insert(self, key: Hashable, value: Any) -> None:
        """Add (key, value), or update the value if key already exists."""
        i, found = self._find_slot(key)
        if found:
            self._slots[i] = (key, value)
            return
        if self._max_load is not None and (self._size + 1) / len(self._slots) > self._max_load:
            self._resize(2 * len(self._slots))
            i, _ = self._find_slot(key)
        if i == -1:
            raise OverflowError("hash table is full")
        self._slots[i] = (key, value)
        self._size += 1

    def search(self, key: Hashable) -> Any | None:
        """Return the value for key, or None if absent."""
        i, found = self._find_slot(key)
        return self._slots[i][1] if found else None

    def remove(self, key: Hashable) -> bool:
        """Remove key (Method 1 from the notes).  Return False if absent.

        1. Find the record and make its spot empty.
        2. For every record that follows it in the cluster:
           - determine the record's hash index (home);
           - if the empty spot lies between home and the record's current
             location (going around the circle), the record is on the
             wrong side of the gap: move it into the empty spot, and its
             old location becomes the empty spot.
        3. Stop at the first empty slot (end of the cluster).
        """
        empty, found = self._find_slot(key)
        if not found:
            return False
        m = len(self._slots)
        self._slots[empty] = None
        self._size -= 1

        curr = (empty + 1) % m
        while self._slots[curr] is not None:
            home = self._home(self._slots[curr][0])
            # Is `empty` within the circular range [home, curr)?  Compare how
            # far each position is from home, walking forward around the table.
            if (empty - home) % m < (curr - home) % m:
                self._slots[empty] = self._slots[curr]
                self._slots[curr] = None
                empty = curr
            curr = (curr + 1) % m
        return True

    def _resize(self, new_capacity: int) -> None:
        old = self._slots
        self._slots = [None] * new_capacity
        self._size = 0
        for record in old:
            if record is not None:
                i, _ = self._find_slot(record[0])
                self._slots[i] = record
                self._size += 1

    def layout(self) -> list[Hashable | None]:
        """Key stored in each slot (None = empty), for printing/testing."""
        return [r[0] if r is not None else None for r in self._slots]
```

Check the removal test on the example: after k3 is removed from index 9, `empty = 9`. Next is k5 at `curr = 0` with `home = 8`: $(9-8) \bmod 10 = 1$ is less than $(0-8) \bmod 10 = 2$, so k5 moves to 9 and `empty` becomes 0. Then k4 at `curr = 1` with `home = 1`: $(0-1) \bmod 10 = 9$ is not less than $(1-1) \bmod 10 = 0$, so k4 stays. Index 2 is empty, so we stop.

Reproducing the example (a dictionary supplies the hash indexes from the table above, and resizing is turned off so the table keeps 10 slots):

```python
example_hash = {"k1": 8, "k2": 7, "k3": 9, "k4": 1,
                "k5": 8, "k6": 9, "k7": 8}
t = LinearProbingTable(10, hash_fn=example_hash.__getitem__, max_load=None)
for k in ["k1", "k2", "k3", "k4"]:
    t.insert(k, k.upper())
t.insert("k5", "K5")                    # probes 8, 9, 0 -> placed at 0
print("after inserting k1..k5:", t.layout())
assert t.remove("k3")                   # k5 moves back to 9, k4 stays at 1
print("after removing k3:     ", t.layout())
```

Output:

```text
after inserting k1..k5: ['k5', 'k4', None, None, None, None, None, 'k2', 'k1', 'k3']
after removing k3:      [None, 'k4', None, None, None, None, None, 'k2', 'k1', 'k5']
```

The full file `code/F-Tables/linear_probing.py` also tests a table that wraps around the end of the array, a completely full fixed-size table, and 200 random sequences of operations checked against a Python `dict`.

:::note
In normal use (`max_load=0.5`), the table doubles before it becomes more than half full, so there is always an empty slot and `_find_slot` never needs the "table is full" case. A fixed-size table (`max_load=None`) can fill up completely, which is why the probe loop runs at most `m` times.
:::

## Method 2: Tombstoning

Tombstoning is a method that is fairly easy to implement. It requires each element to not only store the record, but also a status of element. There are three statuses:

- Empty - nothing has ever been inserted into this spot
- Used/Occupied - a record is stored here
- Deleted - something was here but it has been deleted. Note this is NOT exactly the same as empty. You will see why in a moment.

### Insertion

- If it is not there, start looking for the first "open" spot. An open spot is the first probe index that is either deleted or empty.

### Searching

The search algorithm is as follows:

- use hash function to find index of where an item should be.
- Check to see if the item's key matches that of key we are looking for
- If it isn't there search for key-value pairs in the "next" slot according to the probing method until either it found, or until an we hit an empty slot.
- NOTE: it is important **not** to search the whole array till you get back to the starting index. As soon as you see an empty slot, your search needs to stop. If you don't, your search will be incredibly slow for any item that doesn't exist.

:::danger

Note that only empty slots stop searching not deleted slots

:::

### Removal

The removal algorithm is as follows:

- search for the record with matching key.
- If you find it, mark the spot as deleted

Suppose we the following 6 keys and their associated hash indices (these are picked so that collisions will definitely occur). Let us then insert these 5 keys from k1 to k5 in that order.

| Key | Hash index |
|---|---|
| k1 | 8 |
| k2 | 7 |
| k3 | 9 |
| k4 | 7 |
| k5 | 8 |
| k6 | 9 |

Insert k1 to k3 (no collisions, so they go to their hash indices)

![](./images/hash2.png)

Insert k4. probe sequence of k4 is $\{ (7+0)\%10, (7+1)\%10 , (7+2)\%10, (7+3)\%10, (7+4)\%10, (7+5)\%10, \dots \} = \{7, 8, 9, 0, 1, 2 \dots \}$. Thus, we place k4 into index 0 because 7, 8 and 9 are all occupied

![](./images/hash3.png)

Insert k5. probe sequence of k5 is $\{ (8+0)\%10, (8+1)\%10 , (8+2)\%10, (8+3)\%10, (8+4)\%10, (8+5)\%10, \dots \} = \{8, 9, 0, 1, 2, 3 \dots \}$. Thus, we place k5 into index 1 because 8, 9 and 0 are all occupied

![](./images/hash4.png)

Suppose we then decided to do a search. First lets search for something that isn't there, k6. k6's probe sequence is: $\{ (9+0)\%10, (9+1)\%10 , (9+2)\%10, (9+3)\%10, (9+4)\%10, (9+5)\%10, \dots \} = \{9, 0, 1, 2, 3, 4 \dots \}$. We begin looking at the first probe index. We proceed until we get to index 2. Since index 2 is empty, we can stop searching

![](./images/hash6.png)

If we were to search for something that is there (k5 for example), here is what we would do. Probe sequence for k5 is $\{8, 9, 0, 1, 2, 3 \dots \}$. Thus, we would start search at 8, we would look at indices 8,9,0, and 1. At index 1 we find k5 so we stop

![](./images/hash5.png)

Suppose we delete k3. All we need to do is find it, and mark the spot as deleted

![](./images/hash7.png)

When a spot is deleted, we still continue when we search... thus if we were to look for k5, we do not stop on deleted, we must keep going.

![](./images/hash8.png)

### Quadratic Probing

With linear probing everytime two records get placed beside each other in adjacent slots, we create a higher probability that a third record will result in a collision (think of it as a target that got bigger). One way to avoid this is to use a different probing method so that records are placed further away instead of immediately next to the first spot. In quadratic probing, instead of using the next spot, we use a quadratic formula in the probing sequence. The general form of this algorithm for probe sequence i is: $hash(k)+{c_1}i + {c_2}i^2$. At it's simplest we can use $hash(k)+i^2$. Thus, we can use: $\{ hash(k), (hash(k)+1)\%m, (hash(k)+4) \% m, (hash(k)+9)\%m, \dots \}$

| Key | Hash index |
|---|---|
| k1 | 8 |
| k2 | 7 |
| k3 | 9 |
| k4 | 7 |
| k5 | 8 |
| k6 | 9 |

#### Quadratic Probing Example

Insert k1 to k3 (no collisions, so they go to their hash indices)

![](./images/hash9.png)

Insert k4. probe sequence of k4 is $\{ (7+0^2)\%10, (7+1^2)\%10 , (7+2^2)\%10, (7+3^2)\%10, (7+4^2)\%10, (7+5^2)\%10, \dots \} = \{7, 8, 1, 6, 3, 2 \dots \}$. Thus, we place k4 into index 1 because 7 and 8 are both occupied

![](./images/hash10.png)

Insert k5. probe sequence of k5 is $\{ (8+0^2)\%10, (8+1^2)\%10 , (8+2^2)\%10, (8+3^2)\%10, (8+4^2)\%10, (8+5^2)\%10, \dots \} = \{8, 9, 2, 7, 4, 3 \dots \}$. Thus, we place k5 into index 2 because 8 and 9 are both occupied

![](./images/hash11.png)

Likewise searching involves probing along its quadratic probing sequence. Thus, searching for k6 involves the probe sequence $\{ (9+0^2)\%10, (9+1^2)\%10 , (9+2^2)\%10, (9+3^2)\%10, (9+4^2)\%10, (9+5^2)\%10, \dots \} = \{9, 0, 3, 8, 5, 4 \dots \}$. We search index 9, then index 0. We can stop at this point as index 0 is empty

![](./images/hash12.png)

### Double Hashing

Double hashing addresses the same problem as quadratic probing. Instead of using a quadratic sequence to determine the next empty spot, we have 2 different hash functions, $hash_1(k)$and $hash_2(k)$. We use the first hash function to determine its general position, then use the second to calculate an offset for probes. Thus the probe sequence is calculated as: $\{ hash_1(k), (hash_1(k) + hash_2(k))\%m, (hash_1(k) + 2 hash_2(k))\%m, (hash_1(k) + 3 hash_2(k))\%m, \dots \}$

| Key | Hash1(key) | Hash2(key) |
|---|---|---|
| k1 | 8 | 6 |
| k2 | 7 | 2 |
| k3 | 9 | 5 |
| k4 | 7 | 4 |
| k5 | 8 | 3 |
| k6 | 9 | 2 |

Double uses a second hash function to calculating a probing offset. Thus, the first hash function locates the record (initial probe index)... should there be a collision, the next probe sequence is a hash2(key) away.

Again we start off with hashing k1, k2 and k3 which do not have any collisions

![](./images/hash2.png)

Insert k4. probe sequence of k4 is $\{ (7+0 (4))\%10, (7+1(4))\%10 , (7+2(4))\%10, (7+3(4))\%10, \dots \} = \{7, 1, 5, 9, \dots \}$. Thus, we place k4 into index 1 because 7 was occupied

![](./images/hash10.png)

Insert k5. probe sequence of k5 is $\{ (8+0 (3))\%10, (8+1(3))\%10 , (8+2(3))\%10, (8+3(3))\%10, \dots \} = \{8, 1, 4, 7, \dots \}$. Thus, we place k5 into index 4 because 8 and 1 were occupied

![](./images/hash16a.png)

## Python implementation of Method 2 (tombstones) with all three probing methods

:::info Added for the Python edition
This section implements tombstone removal with linear probing, quadratic probing and double hashing, and checks all three against the examples above.
:::

Every slot stores a status (`EMPTY`, `OCCUPIED` or `DELETED`) as well as the record. The probing method only changes which index the $i$-th probe looks at, so one class can support all three:

- linear: $(hash(k) + i) \bmod m$
- quadratic: $(hash(k) + i^2) \bmod m$
- double hashing: $(hash_1(k) + i \cdot hash_2(k)) \bmod m$

Insertion follows the notes: first search for the key (so an existing record is updated, not duplicated), remembering the first "open" (deleted or empty) slot on the way. If the key isn't found, the record goes into that first open slot.

```python
from __future__ import annotations

from enum import Enum
from typing import Any, Callable, Hashable, Iterator


class Status(Enum):
    EMPTY = "empty"
    OCCUPIED = "occupied"
    DELETED = "deleted"


class Slot:
    __slots__ = ("status", "key", "value")

    def __init__(self) -> None:
        self.status = Status.EMPTY
        self.key: Hashable = None
        self.value: Any = None


class OpenAddressingTable:
    """Hash table with tombstone deletion and a choice of probing method.

    Parameters
    ----------
    capacity:  number of slots (m).
    probing:   "linear", "quadratic" or "double".
    hash_fn:   key -> int, gives the first probe index.
    hash2_fn:  key -> int, the step size for double hashing.  Must never
               be 0 (mod m).  Default: 1 + hash(k) % (m - 1), which is
               coprime to m whenever m is prime.
    max_load:  grow when (records + tombstones) / m would exceed this.
               ``None`` = fixed size.
    """

    def __init__(
        self,
        capacity: int = 11,
        probing: str = "linear",
        hash_fn: Callable[[Hashable], int] = hash,
        hash2_fn: Callable[[Hashable], int] | None = None,
        max_load: float | None = 0.5,
    ) -> None:
        if probing not in ("linear", "quadratic", "double"):
            raise ValueError(f"unknown probing method {probing!r}")
        if capacity < 2:
            raise ValueError("capacity must be at least 2")
        self._slots = [Slot() for _ in range(capacity)]
        self._probing = probing
        self._hash_fn = hash_fn
        self._hash2_fn = hash2_fn
        self._max_load = max_load
        self._size = 0          # OCCUPIED slots
        self._deleted = 0       # DELETED slots (tombstones)

    def _step(self, key: Hashable) -> int:
        m = len(self._slots)
        if self._hash2_fn is not None:
            return self._hash2_fn(key)
        return 1 + self._hash_fn(key) % (m - 1)

    def probe_sequence(self, key: Hashable) -> Iterator[int]:
        """Yield the first m probe indexes for key."""
        m = len(self._slots)
        h = self._hash_fn(key) % m
        step = self._step(key) if self._probing == "double" else 0
        for i in range(m):
            if self._probing == "linear":
                yield (h + i) % m
            elif self._probing == "quadratic":
                yield (h + i * i) % m
            else:
                yield (h + i * step) % m

    def _find(self, key: Hashable) -> tuple[int, int]:
        """Return (index of key or -1, first open index on the path or -1)."""
        first_open = -1
        for i in self.probe_sequence(key):
            slot = self._slots[i]
            if slot.status is Status.EMPTY:
                return -1, (first_open if first_open != -1 else i)
            if slot.status is Status.DELETED:
                if first_open == -1:
                    first_open = i          # remember it, but keep searching
            elif slot.key == key:
                return i, first_open
        return -1, first_open

    def insert(self, key: Hashable, value: Any) -> None:
        """Update key if present, otherwise store it in the first open
        (deleted or empty) slot of its probe sequence."""
        found, open_i = self._find(key)
        if found != -1:
            self._slots[found].value = value
            return
        m = len(self._slots)
        if self._max_load is not None and (self._size + self._deleted + 1) / m > self._max_load:
            self._resize(next_prime(2 * m))
            found, open_i = self._find(key)
        if open_i == -1:
            raise OverflowError("no open slot on this key's probe sequence")
        slot = self._slots[open_i]
        if slot.status is Status.DELETED:
            self._deleted -= 1
        slot.status, slot.key, slot.value = Status.OCCUPIED, key, value
        self._size += 1

    def search(self, key: Hashable) -> Any | None:
        found, _ = self._find(key)
        return self._slots[found].value if found != -1 else None

    def remove(self, key: Hashable) -> bool:
        """Find the record and mark its slot DELETED."""
        found, _ = self._find(key)
        if found == -1:
            return False
        slot = self._slots[found]
        slot.status, slot.key, slot.value = Status.DELETED, None, None
        self._size -= 1
        self._deleted += 1
        return True

    def _resize(self, new_capacity: int) -> None:
        """Rehash live records into a new array; tombstones are dropped."""
        old = self._slots
        self._slots = [Slot() for _ in range(new_capacity)]
        self._size = self._deleted = 0
        for slot in old:
            if slot.status is Status.OCCUPIED:
                self.insert(slot.key, slot.value)
```

A few design points:

- **Tombstones count towards the load.** A table full of `DELETED` slots has no `EMPTY` slot to stop an unsuccessful search, so the resize test uses `(records + tombstones) / m`. Resizing re-inserts only the live records, which clears out all the tombstones.
- **Prime table sizes.** When the table grows it picks the next prime after $2m$ (`next_prime` is a small helper in the full file). With a prime $m$, any double hashing step between 1 and $m-1$ eventually visits every slot, and quadratic probing is guaranteed to find an empty slot as long as $\lambda \le 1/2$.
- **The quadratic probing example uses $m = 10$,** which is not prime. With $m = 10$ the offsets $i^2 \bmod 10$ are only ever 0, 1, 4, 5, 6 or 9, so a key can reach at most 6 of the 10 slots. The tests in `code/F-Tables/open_addressing.py` show that once those 6 slots are taken, an insert fails even though 4 slots are still free.

Reproducing the examples from this page with $m = 10$ and the hash values from the tables:

```python
hash1 = {"k1": 8, "k2": 7, "k3": 9, "k4": 7, "k5": 8, "k6": 9}
t = OpenAddressingTable(10, "linear", hash1.__getitem__, max_load=None)
for k in ["k1", "k2", "k3", "k4", "k5"]:
    t.insert(k, k.upper())
assert t.remove("k3")
t.insert("k6", "K6")                    # reuses the first open slot: 9
print("tombstone (linear):", t.layout())
q = OpenAddressingTable(10, "quadratic", hash1.__getitem__, max_load=None)
for k in ["k1", "k2", "k3", "k4", "k5"]:
    q.insert(k, k.upper())
print("quadratic:         ", q.layout())
hash2 = {"k1": 6, "k2": 2, "k3": 5, "k4": 4, "k5": 3, "k6": 2}
d = OpenAddressingTable(10, "double", hash1.__getitem__, hash2.__getitem__, max_load=None)
for k in ["k1", "k2", "k3", "k4", "k5"]:
    d.insert(k, k.upper())
print("double hashing:    ", d.layout())
```

Output:

```text
tombstone (linear): ['k4', 'k5', None, None, None, None, None, 'k2', 'k1', 'k6']
quadratic:          [None, 'k4', 'k5', None, None, None, None, 'k2', 'k1', 'k3']
double hashing:     [None, 'k4', None, None, 'k5', None, None, 'k2', 'k1', 'k3']
```

The first line goes one step past the notes: after k3 is deleted, inserting k6 (hash index 9) reuses the deleted slot at index 9 instead of travelling on to index 2. The test file also checks every probe sequence and probe path given in the notes (for example, that a search for k5 after deleting k3 still looks at indices 8, 9, 0 and 1).

## Comparing the two removal methods

:::info Added for the Python edition
This section compares the two removal methods described on this page.
:::

| | Method 1: move records back | Method 2: tombstones |
|---|---|---|
| Works with | linear probing only (relies on clusters being contiguous) | any probing method |
| Cost of a removal | search + walk the rest of the cluster | search only |
| Effect on later searches | none: the table looks as if the key was never inserted | deleted slots don't stop searches, so they slow searches down until the next resize |
| Extra memory | none | a status for every slot |
| Load factor to watch | records / m | (records + tombstones) / m |

## Expected number of probes

:::info Added for the Python edition
This section gives the standard formulas for how many probes linear probing needs.
:::

Under the uniform hashing assumption, Knuth's analysis of linear probing gives these approximate expected numbers of probes for a table with load factor $\lambda < 1$:

$$
\text{successful search} \approx \frac{1}{2}\left(1 + \frac{1}{1-\lambda}\right)
\qquad
\text{unsuccessful search or insertion} \approx \frac{1}{2}\left(1 + \frac{1}{(1-\lambda)^2}\right)
$$

| $\lambda$ | 0.25 | 0.5 | 0.75 | 0.9 |
|---|---|---|---|---|
| successful search | 1.17 | 1.5 | 2.5 | 5.5 |
| unsuccessful search | 1.39 | 2.5 | 8.5 | 50.5 |

The cost is small while the table is less than about half full and grows very quickly as it fills up. This is the effect of clustering, and it is why open addressing tables are resized long before they are full.

## How Python's `dict` uses open addressing

:::info Added for the Python edition
This section explains how CPython's built-in `dict` applies the ideas on this page.
:::

CPython's `dict` (and `set`) are open addressing hash tables. The details are in the comments of [`Objects/dictobject.c`](https://github.com/python/cpython/blob/main/Objects/dictobject.c):

- **Probing.** The table size is always a power of 2, and the first probe is `hash & mask` (the low bits of the hash). Instead of linear probing, CPython uses a pseudo-random sequence that also mixes in the higher bits of the hash: `perturb >>= 5` followed by `i = (5*i + perturb + 1) & mask`. Once `perturb` has shifted down to 0, the recurrence $i \to 5i + 1 \pmod{2^k}$ visits every slot, so a search always reaches an empty slot.
- **Removal uses tombstones.** A deleted key leaves behind a "dummy" entry (`DKIX_DUMMY`) that does not stop a search, which is Method 2 on this page.
- **Load factor.** A dict resizes once two thirds of its slots are in use (counting dummies), so $\lambda$ stays at or below 2/3. Resizing rebuilds the table and drops the dummies.
- **Compact layout and ordering.** Since Python 3.6 the hash table itself only stores small integer indexes into a separate, densely packed array of `(hash, key, value)` entries kept in insertion order. That saves memory and is why dicts preserve insertion order (guaranteed by the language since Python 3.7).

You can see the probe order with this small function from `code/F-Tables/open_addressing.py`:

```python
def cpython_probe_sequence(h: int, table_size: int, count: int) -> list[int]:
    """First `count` slots CPython's dict probes for hash h (table_size = 2**k).

    Mirrors the loop in CPython's Objects/dictobject.c:
        perturb = hash;  i = hash & mask
        perturb >>= 5;   i = (i*5 + perturb + 1) & mask   (repeat)
    """
    mask = table_size - 1
    perturb = h & 0xFFFFFFFFFFFFFFFF        # C treats the hash as unsigned
    i = perturb & mask
    seq = [i]
    while len(seq) < count:
        perturb >>= 5
        i = (i * 5 + perturb + 1) & mask
        seq.append(i)
    return seq
```

For a hash of 0 in a table of size 8, the probe sequence is 0, 1, 6, 7, 4, 5, 2, 3: every slot exactly once before it repeats.

## Practice questions

:::info Added for the Python edition
These questions let you check your understanding of this page.
:::

1. Using linear probing with Method 1 on the example table (after k1 to k5 were inserted), remove k2 instead of k3. Which records move, and what does the final table look like?
2. With tombstones, why can't a search stop when it reaches a deleted slot?
3. A table uses quadratic probing with $m = 10$. Every key hashes to index 0. How many keys can it hold before an insertion fails?
4. Why must $hash_2(k)$ never be 0 in double hashing? What could go wrong if $hash_2(k) = 5$ and $m = 10$?
5. Using the formulas above, roughly how many probes does an unsuccessful search take in a linear probing table with $\lambda = 2/3$ (the most a Python `dict` allows)?

:::tip Answers
1. Index 7 becomes empty. k1 (index 8, hash 8): the empty spot is not between 8 and 8, so it stays. k3 (index 9, hash 9) stays. k5 (index 0, hash 8): the empty spot 7 is not in the range 8, 9, 0, so it stays. k4 (index 1, hash 1) stays. Index 2 is empty, so we stop. Nothing moves: `['k5', 'k4', None, None, None, None, None, None, 'k1', 'k3']`.
2. The record we are looking for may have been placed further along the probe sequence when the deleted slot was still occupied. Stopping at the deleted slot would miss it.
3. Six: the offsets $i^2 \bmod 10$ only reach slots 0, 1, 4, 5, 6 and 9.
4. If $hash_2(k) = 0$, every probe is at the same index, so the search never moves. If $hash_2(k) = 5$ with $m = 10$, the probes alternate between only two slots ($h$ and $h + 5$). The step size must be coprime with $m$, which is easiest to guarantee by making $m$ prime.
5. $\frac{1}{2}\left(1 + \frac{1}{(1/3)^2}\right) = \frac{1}{2}(1 + 9) = 5$ probes. (CPython's perturbed probing avoids long clusters, so it does better than plain linear probing would.)
:::
