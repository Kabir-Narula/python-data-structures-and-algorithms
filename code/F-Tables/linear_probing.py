"""Hash table using linear probing (open addressing), "Method 1" in the notes.

Each slot holds at most one record.  The probe sequence for key k is

    hash(k), (hash(k)+1) % m, (hash(k)+2) % m, ...

Removal follows the notes exactly: empty the slot, then walk the rest of
the cluster and move back any record whose probe path passes through the
empty spot (so no tombstones are needed).
"""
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

    @property
    def capacity(self) -> int:
        return len(self._slots)

    def load_factor(self) -> float:
        return self._size / len(self._slots)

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

    def probe_path(self, key: Hashable) -> list[int]:
        """Indexes a search for key would look at (for illustration)."""
        m = len(self._slots)
        i = self._home(key)
        path = []
        for _ in range(m):
            path.append(i)
            record = self._slots[i]
            if record is None or record[0] == key:
                break
            i = (i + 1) % m
        return path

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

    def __contains__(self, key: Hashable) -> bool:
        return self._find_slot(key)[1]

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

    def items(self) -> Iterator[Record]:
        return (r for r in self._slots if r is not None)

    def layout(self) -> list[Hashable | None]:
        """Key stored in each slot (None = empty), for printing/testing."""
        return [r[0] if r is not None else None for r in self._slots]


if __name__ == "__main__":
    import random

    # The example from the notes (m = 10).
    example_hash = {"k1": 8, "k2": 7, "k3": 9, "k4": 1,
                    "k5": 8, "k6": 9, "k7": 8}
    t = LinearProbingTable(10, hash_fn=example_hash.__getitem__, max_load=None)
    for k in ["k1", "k2", "k3", "k4"]:
        t.insert(k, k.upper())
    assert t.layout() == [None, "k4", None, None, None, None, None, "k2", "k1", "k3"]

    t.insert("k5", "K5")                    # probes 8, 9, 0 -> placed at 0
    assert t.layout() == ["k5", "k4", None, None, None, None, None, "k2", "k1", "k3"]
    print("after inserting k1..k5:", t.layout())

    assert t.probe_path("k6") == [9, 0, 1, 2] and t.search("k6") is None
    assert t.probe_path("k5") == [8, 9, 0] and t.search("k5") == "K5"

    assert t.remove("k3")                   # k5 moves back to 9, k4 stays at 1
    assert t.layout() == [None, "k4", None, None, None, None, None, "k2", "k1", "k5"]
    print("after removing k3:     ", t.layout())
    assert t.search("k5") == "K5" and t.search("k4") == "K4"
    assert not t.remove("k3") and len(t) == 4

    # Updating an existing key does not add a record.
    t.insert("k2", "updated")
    assert t.search("k2") == "updated" and len(t) == 4

    # Fixed-size table: fills up completely, then refuses new keys.
    full = LinearProbingTable(3, hash_fn=lambda k: 0, max_load=None)
    for k in "abc":
        full.insert(k, k)
    assert full.layout() == ["a", "b", "c"] and full.search("z") is None
    full.insert("b", "B")                   # update still allowed
    try:
        full.insert("d", "d")
        raise AssertionError("expected OverflowError")
    except OverflowError:
        pass
    assert full.remove("a")                 # b and c both shift back
    assert full.layout() == ["b", "c", None] and full.search("c") == "c"

    # Wrap-around removal: cluster spans the end and the front of the table.
    w = LinearProbingTable(5, hash_fn={"x": 3, "y": 4, "z": 3, "q": 0}.__getitem__, max_load=None)
    for k in "xyzq":
        w.insert(k, k)
    assert w.layout() == ["z", "q", None, "x", "y"]
    assert w.remove("x")
    assert w.layout() == ["q", None, None, "z", "y"]
    assert all(w.search(k) == k for k in "yzq")

    # Randomized test against Python's dict, with a deliberately poor hash so
    # that clusters and wrap-around happen constantly.
    rng = random.Random(1)
    for trial in range(200):
        table = LinearProbingTable(rng.randint(1, 4), hash_fn=lambda k: k // 3)
        ref: dict[int, int] = {}
        for _ in range(300):
            k = rng.randrange(40)
            op = rng.random()
            if op < 0.5:
                table.insert(k, trial)
                ref[k] = trial
            elif op < 0.8:
                assert table.remove(k) == (ref.pop(k, None) is not None)
            else:
                assert table.search(k) == ref.get(k)
            assert len(table) == len(ref) and table.load_factor() <= 0.5
        assert dict(table.items()) == ref

    print("linear_probing.py: all tests passed")
