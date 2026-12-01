"""Open addressing with tombstones ("Method 2") and three probing methods.

Every slot has a status:

* EMPTY    - nothing has ever been stored here (stops a search)
* OCCUPIED - a record is stored here
* DELETED  - a record used to be here (a "tombstone"; does NOT stop a search)

The probe sequence for probe number i = 0, 1, 2, ... is

* linear:    (hash(k) + i)            % m
* quadratic: (hash(k) + i*i)          % m
* double:    (hash1(k) + i*hash2(k))  % m
"""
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


def next_prime(n: int) -> int:
    """Smallest prime >= n (n >= 2).  Prime sizes help quadratic/double hashing."""
    def is_prime(x: int) -> bool:
        if x < 2:
            return False
        d = 2
        while d * d <= x:
            if x % d == 0:
                return False
            d += 1
        return True
    while not is_prime(n):
        n += 1
    return n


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

    def __len__(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        return len(self._slots)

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

    def probe_path(self, key: Hashable) -> list[int]:
        """Indexes a search for key looks at before stopping."""
        path = []
        for i in self.probe_sequence(key):
            path.append(i)
            slot = self._slots[i]
            if slot.status is Status.EMPTY or (slot.status is Status.OCCUPIED and slot.key == key):
                break
        return path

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

    def __contains__(self, key: Hashable) -> bool:
        return self._find(key)[0] != -1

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

    def items(self) -> Iterator[tuple[Hashable, Any]]:
        return ((s.key, s.value) for s in self._slots if s.status is Status.OCCUPIED)

    def layout(self) -> list[str | None]:
        """Key in each slot, "<deleted>" for tombstones, None for empty."""
        out: list[str | None] = []
        for s in self._slots:
            if s.status is Status.OCCUPIED:
                out.append(s.key)
            elif s.status is Status.DELETED:
                out.append("<deleted>")
            else:
                out.append(None)
        return out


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


if __name__ == "__main__":
    hash1 = {"k1": 8, "k2": 7, "k3": 9, "k4": 7, "k5": 8, "k6": 9}
    E = None

    # ---- Method 2 (tombstones) with linear probing, example from the notes
    t = OpenAddressingTable(10, "linear", hash1.__getitem__, max_load=None)
    for k in ["k1", "k2", "k3", "k4", "k5"]:
        t.insert(k, k.upper())
    assert t.layout() == ["k4", "k5", E, E, E, E, E, "k2", "k1", "k3"]
    assert t.probe_path("k6") == [9, 0, 1, 2] and t.search("k6") is None
    assert t.probe_path("k5") == [8, 9, 0, 1] and t.search("k5") == "K5"
    assert t.remove("k3")
    assert t.layout() == ["k4", "k5", E, E, E, E, E, "k2", "k1", "<deleted>"]
    assert t.probe_path("k5") == [8, 9, 0, 1] and t.search("k5") == "K5"
    assert not t.remove("k3") and len(t) == 4
    t.insert("k6", "K6")                    # reuses the first open slot: 9
    assert t.layout()[9] == "k6"
    print("tombstone (linear):", t.layout())

    # ---- Quadratic probing example
    q = OpenAddressingTable(10, "quadratic", hash1.__getitem__, max_load=None)
    for k in ["k1", "k2", "k3", "k4", "k5"]:
        q.insert(k, k.upper())
    assert list(q.probe_sequence("k4"))[:6] == [7, 8, 1, 6, 3, 2]
    assert list(q.probe_sequence("k5"))[:6] == [8, 9, 2, 7, 4, 3]
    assert q.layout() == [E, "k4", "k5", E, E, E, E, "k2", "k1", "k3"]
    assert list(q.probe_sequence("k6"))[:6] == [9, 0, 3, 8, 5, 4]
    assert q.probe_path("k6") == [9, 0] and q.search("k6") is None
    print("quadratic:         ", q.layout())

    # ---- Double hashing example
    hash2 = {"k1": 6, "k2": 2, "k3": 5, "k4": 4, "k5": 3, "k6": 2}
    d = OpenAddressingTable(10, "double", hash1.__getitem__, hash2.__getitem__, max_load=None)
    for k in ["k1", "k2", "k3", "k4", "k5"]:
        d.insert(k, k.upper())
    assert list(d.probe_sequence("k4"))[:4] == [7, 1, 5, 9]
    assert list(d.probe_sequence("k5"))[:4] == [8, 1, 4, 7]
    assert d.layout() == [E, "k4", E, E, "k5", E, E, "k2", "k1", "k3"]
    print("double hashing:    ", d.layout())

    # Quadratic probing on m = 10 only ever reaches some slots: with every
    # key hashing to 0, the reachable offsets i*i % 10 are {0, 1, 4, 5, 6, 9}.
    stuck = OpenAddressingTable(10, "quadratic", lambda k: 0, max_load=None)
    for k in range(6):
        stuck.insert(k, k)
    try:
        stuck.insert(99, 99)                # 4 slots free, none reachable
        raise AssertionError("expected OverflowError")
    except OverflowError:
        pass

    # General use: every method, automatic growth, random ops vs dict.
    import random
    rng = random.Random(7)
    for method in ("linear", "quadratic", "double"):
        table = OpenAddressingTable(probing=method)
        ref: dict[int, int] = {}
        for step in range(3000):
            k = rng.randrange(300)
            r = rng.random()
            if r < 0.5:
                table.insert(k, step)
                ref[k] = step
            elif r < 0.8:
                assert table.remove(k) == (k in ref)
                ref.pop(k, None)
            else:
                assert table.search(k) == ref.get(k)
            assert len(table) == len(ref)
        assert dict(table.items()) == ref
        assert table.capacity == next_prime(table.capacity)

    # CPython dict probing: eventually visits every slot of a 2**k table.
    seq = cpython_probe_sequence(hash("python"), 8, 100)
    assert set(seq) == set(range(8))
    assert cpython_probe_sequence(0, 8, 9) == [0, 1, 6, 7, 4, 5, 2, 3, 0]
    assert cpython_probe_sequence(-1, 8, 1) == [7]

    print("open_addressing.py: all tests passed")
