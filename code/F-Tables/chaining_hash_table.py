"""Hash table using chaining (closed addressing).

Every slot of the array holds a singly linked list ("chain") of the records
whose keys hash to that slot.  Python's garbage collector frees a node as
soon as nothing refers to it, so removing a node only means unlinking it.
"""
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

    def __contains__(self, key: Hashable) -> bool:
        curr = self._table[self._hash_index(key)]
        while curr is not None:
            if curr.key == key:
                return True
            curr = curr.next
        return False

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

    def items(self) -> Iterator[tuple[Hashable, Any]]:
        """Enumerate every record (in no particular order)."""
        for head in self._table:
            curr = head
            while curr is not None:
                yield curr.key, curr.value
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


if __name__ == "__main__":
    # Reproduce the example from the notes with m = 10 slots.
    m = 10
    example_hash = {"k1": 0, "k2": m - 3, "k3": m - 1,
                    "k4": m - 3, "k5": 0, "k6": m - 3}
    t = ChainingHashTable(capacity=m, hash_fn=example_hash.__getitem__, max_load=None)
    for k in ["k1", "k2", "k3", "k4", "k5", "k6"]:
        t.insert(k, k.upper())
    chains = t.chains()
    assert chains[0] == ["k1", "k5"]
    assert chains[m - 3] == ["k2", "k4", "k6"]
    assert chains[m - 1] == ["k3"]
    assert all(chains[i] == [] for i in (1, 2, 3, 4, 5, 6, m - 2))
    for i, chain in enumerate(chains):
        if chain:
            print(i, " -> ".join(chain))
    assert len(t) == 6 and t.load_factor() == 0.6

    # search / update / remove in the middle, head and tail of a chain
    assert t.search("k4") == "K4" and t.search("k6") == "K6"
    t.insert("k4", "new")
    assert t.search("k4") == "new" and len(t) == 6
    assert t.remove("k4") and t.chains()[m - 3] == ["k2", "k6"]
    assert t.remove("k2") and t.chains()[m - 3] == ["k6"]
    assert t.remove("k6") and t.chains()[m - 3] == []
    assert not t.remove("k6")
    assert t.search("k6") is None and "k6" not in t and "k1" in t
    assert len(t) == 3

    # General use with Python's hash() and automatic resizing.
    h = ChainingHashTable(capacity=2)
    assert len(h) == 0 and h.search("x") is None and not h.remove("x")
    for i in range(1000):
        h.insert(f"key{i}", i)
        assert h.load_factor() <= 1.0
    assert len(h) == 1000 and h.capacity == 1024
    assert all(h.search(f"key{i}") == i for i in range(1000))
    for i in range(0, 1000, 2):
        assert h.remove(f"key{i}")
    assert len(h) == 500
    assert all((f"key{i}" in h) == (i % 2 == 1) for i in range(1000))
    assert sorted(v for _, v in h.items()) == list(range(1, 1000, 2))

    # A terrible hash function (everything collides) still works: one
    # long chain, i.e. the Theta(n) worst case.
    bad = ChainingHashTable(capacity=16, hash_fn=lambda k: 0, max_load=None)
    for i in range(50):
        bad.insert(i, i * i)
    assert [len(c) for c in bad.chains()] == [50] + [0] * 15
    assert bad.search(49) == 49 * 49 and bad.remove(25) and bad.search(25) is None

    print("chaining_hash_table.py: all tests passed")
