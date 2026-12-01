---
id: chaining
title: "Chaining"
sidebar_position: 33
description: "description of chaining collision resolution method"
---

# Chaining

At every location (hash index) in your hash table store a linked list of items. You only use as many nodes as necessary. Using Chaining the Table will not overflow as you can have as long a chain as you need. However, You will still need to conduct a short linear search of the linked list but if your hash function uniformly distributes the items, the list should not be very long.

For chaining, the runtimes depends on the load factor ($\lambda$) The average length of each chain is $\lambda$ . $\lambda$ is the number of expected probes needed for either an insertion or an unsuccessful search. For a successful search it is $1+ {\lambda \over 2}$ probes.

While it is possible for $\lambda >1$, it is generally not a great idea to be too much over. Your goal isn't to search long chains as that is very slow. The ability to have long chains is more of a safety feature... you should try to still have as short a chain as possible.

Chaining is a simple way of handling collisions. Instead of storing the key-value pair $(k,v)$ into the array (with capacity $m$) directly, chaining creates an array of linked lists, initially all empty. For each operation involving key $k$

- calculate $i=hashIndex(k,m)$
- perform operation (insert/delete/search) on the linked list at array\[i\]

## Example

Suppose we were to have 6 keys $(k1,k2,k3,k4,k5,k6)$. The hash function returns as follows for these keys:

- $hashIndex(k1, m)==0$
- $hashIndex(k2,m)==m−3$
- $hashIndex(k3,m)==m−1$
- $hashIndex(k4,m)==m−3$
- $hashIndex(k5,m)==0$
- $hashIndex(k6,m)==m−3$

A table created using chaining would store records as follows (note that only key's are shown in diagram for brevity)

![](./images/chaining1.png)

### Worst case run time

***insert(k,v)*** - cost to find the correct linked list + cost to search for k within the linked list, + cost to add new node or modify existing if k is found

***search(k)*** - cost to find the correct linked list + cost to search for k within the linked list

***delete(k)*** - cost to find the correct linked list + cost to search for k within the linked list + cost to remove a node from list

In each of the above cases, cost of to find the correct linked list is $\theta(1)$ assuming that the cost of calculating hash is constant relative to number keys. We simply need to calculate the hash index, then go to that location

The cost to add a node, modify a node or delete a node (once node has been found) is $\theta(1)$ as that is the cost to remove/insert into linked list given references to appropriate nodes

The cost to search through linked list depends on number of nodes in the linked list. At worst, every single key hashes into exactly the same index. If that is the case, the run time would be $\theta(n)$

Thus, the worst case run time is $\theta(n)$. In reality of course, the performance is significantly better than this and you typically don't encounter this worst case behaviour. Notice that the part that is slow is the search along the linked list. If our linked list is relatively short then the cost to search it would also not take very long.

### Average case run time

We begin by making an assumption called Simple Uniform Hash Assumption (SUHA). This is the assumption that any key is equally likely to hash to any slot. The question then becomes how long are our linked lists? This largely depends on the load factor $\lambda = n/m$ where n is the number of items stored in the linked list and m is the number of slots. The average run time is $\theta( 1 + \lambda)$

## Python implementation

:::info Added for the Python edition
This section gives a complete, tested chaining hash table in Python, including resizing.
:::

Each slot of the array holds the first node of a singly linked list, or `None` if the chain is empty. A new key is added at the end of its chain (insert has to walk the whole chain anyway to make sure the key is not already there), which gives exactly the layout in the diagram above. When a node is unlinked during `remove`, nothing refers to it any more and Python's garbage collector frees it automatically.

To keep chains short, the table doubles its array and **rehashes** every record when the load factor goes above `max_load` (1.0 by default). Every record has to be re-inserted because its index, `hash(key) % m`, depends on `m`. A single resize costs O(n), but since the size doubles each time, the cost spread over all insertions is O(1) per insertion (amortized), just like appending to a Python list.

```python
from __future__ import annotations

from typing import Any, Callable, Hashable, Iterator


class Node:
    """One record in a chain."""

    __slots__ = ("key", "value", "next")

    def __init__(self, key: Hashable, value: Any, next: Node | None = None) -> None:
        self.key = key
        self.value = value
        self.next = next


class ChainingHashTable:
    """A key -> value table that resolves collisions with linked lists.

    Parameters
    ----------
    capacity:  number of slots (m) to start with.
    hash_fn:   function key -> int.  Defaults to Python's built-in ``hash``.
    max_load:  when the load factor n/m would go above this, the array is
               doubled and every record is rehashed.  ``None`` disables
               resizing (handy for reproducing the examples in the notes).
    """

    def __init__(
        self,
        capacity: int = 8,
        hash_fn: Callable[[Hashable], int] = hash,
        max_load: float | None = 1.0,
    ) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._table: list[Node | None] = [None] * capacity
        self._hash_fn = hash_fn
        self._max_load = max_load
        self._size = 0

    # ---- helpers --------------------------------------------------------
    def _hash_index(self, key: Hashable) -> int:
        """i = hashIndex(k, m): which chain this key belongs to.  O(1)."""
        return self._hash_fn(key) % len(self._table)

    def __len__(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        return len(self._table)

    def load_factor(self) -> float:
        return self._size / len(self._table)

    # ---- table operations -----------------------------------------------
    def insert(self, key: Hashable, value: Any) -> None:
        """Add (key, value), or update the value if key is already present.

        Cost: find the chain O(1) + search the chain O(chain length)
        + add/modify a node O(1).
        """
        i = self._hash_index(key)
        prev: Node | None = None
        curr = self._table[i]
        while curr is not None:
            if curr.key == key:
                curr.value = value          # key exists: update
                return
            prev, curr = curr, curr.next
        new_node = Node(key, value)
        if prev is None:
            self._table[i] = new_node       # chain was empty
        else:
            prev.next = new_node            # append at the end of the chain
        self._size += 1
        if self._max_load is not None and self.load_factor() > self._max_load:
            self._resize(2 * len(self._table))

    def search(self, key: Hashable) -> Any | None:
        """Return the value for key, or None if the key is not in the table."""
        curr = self._table[self._hash_index(key)]
        while curr is not None:
            if curr.key == key:
                return curr.value
            curr = curr.next
        return None

    def remove(self, key: Hashable) -> bool:
        """Unlink the node with this key. Return False if it was not found."""
        i = self._hash_index(key)
        prev: Node | None = None
        curr = self._table[i]
        while curr is not None:
            if curr.key == key:
                if prev is None:
                    self._table[i] = curr.next   # removing the first node
                else:
                    prev.next = curr.next
                self._size -= 1
                return True
            prev, curr = curr, curr.next
        return False

    def _resize(self, new_capacity: int) -> None:
        """Rehash every record into a new array.  O(n + m).

        Each key's index depends on m, so records cannot simply be copied
        to the same positions: every one is re-inserted.
        """
        old_table = self._table
        self._table = [None] * new_capacity
        for head in old_table:
            curr = head
            while curr is not None:
                i = self._hash_index(curr.key)
                self._table[i] = Node(curr.key, curr.value, self._table[i])
                curr = curr.next

    def chains(self) -> list[list[Hashable]]:
        """The keys in each chain, slot by slot (for printing/testing)."""
        result = []
        for head in self._table:
            keys = []
            curr = head
            while curr is not None:
                keys.append(curr.key)
                curr = curr.next
            result.append(keys)
        return result
```

The full file, `code/F-Tables/chaining_hash_table.py`, also has `__contains__` (so `key in table` works) and an `items()` generator for enumerating every record.

### Reproducing the example

To get exactly the hash indexes from the example above, we pass a `hash_fn` that looks them up in a dictionary, and turn resizing off:

```python
m = 10
example_hash = {"k1": 0, "k2": m - 3, "k3": m - 1,
                "k4": m - 3, "k5": 0, "k6": m - 3}
t = ChainingHashTable(capacity=m, hash_fn=example_hash.__getitem__, max_load=None)
for k in ["k1", "k2", "k3", "k4", "k5", "k6"]:
    t.insert(k, k.upper())
chains = t.chains()
for i, chain in enumerate(chains):
    if chain:
        print(i, " -> ".join(chain))
```

Output (slot 7 is $m-3$ and slot 9 is $m-1$):

```text
0 k1 -> k5
7 k2 -> k4 -> k6
9 k3
```

In normal use you just call `ChainingHashTable()` and it uses Python's `hash()`. The tests insert 1000 keys into a table that starts with 2 slots: it resizes nine times, ending with 1024 slots, and the load factor never goes above 1.

### Summary of run times

| Operation | Average case (SUHA) | Worst case (all keys in one chain) |
|---|---|---|
| insert / update | $\Theta(1 + \lambda)$ | $\Theta(n)$ |
| search | $\Theta(1 + \lambda)$ | $\Theta(n)$ |
| remove | $\Theta(1 + \lambda)$ | $\Theta(n)$ |
| resize (rehash) | $\Theta(n + m)$, amortized $O(1)$ per insert | $\Theta(n + m)$ |

If the table resizes whenever $\lambda$ passes a constant, $\lambda$ stays bounded and the average cost of every operation is $\Theta(1)$.

:::tip Python note
Many Python implementations of chaining store each chain as a Python `list` of `(key, value)` pairs instead of a linked list. That is simpler and often faster in practice (the list's items sit together in memory), but removing from the middle of a list shifts the items after it. Since chains are short, the difference rarely matters.
:::

### Practice questions

1. A chaining table has $m = 8$ slots and holds $n = 20$ records. What is the load factor, and about how many probes does an unsuccessful search take on average?
2. In `insert`, why do we walk the whole chain before adding the new node, rather than just adding it at the front?
3. After `_resize`, the keys in each chain may be in a different order from before. Why doesn't that matter?

:::tip Answers
1. $\lambda = 20/8 = 2.5$. An unsuccessful search looks at the whole chain, about $\lambda = 2.5$ nodes on average.
2. Keys in a table must be unique. We have to check that the key isn't already in the chain (and update it if it is) before adding a new node.
3. A table is an unordered collection. Search only needs to find the right chain and then check every node in it, so the order within a chain doesn't affect correctness.
:::
