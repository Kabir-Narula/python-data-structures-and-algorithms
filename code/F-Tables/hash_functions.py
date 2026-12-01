"""Hash functions, hash indexes and the load factor.

Examples for the "Hash Tables" page:

* the telephone number example (first 4 digits vs last 4 digits)
* a bad (additive) and a good (polynomial) string hash
* turning any Python ``hash()`` value into an array index
* the load factor lambda = n / m
"""
from __future__ import annotations

import sys
from collections import Counter
from typing import Hashable


def phone_hash_first4(phone: str) -> int:
    """Bad hash: area code + first digit. Index range 0-9999."""
    digits = "".join(ch for ch in phone if ch.isdigit())
    return int(digits[:4])


def phone_hash_last4(phone: str) -> int:
    """Better hash: last 4 digits. Index range 0-9999."""
    digits = "".join(ch for ch in phone if ch.isdigit())
    return int(digits[-4:])


def additive_string_hash(s: str, m: int) -> int:
    """Bad string hash: add up the character codes.

    Every anagram ("cat", "act", "tac") gets the same index, and short
    strings can only reach small sums, so keys are not spread out.
    """
    return sum(ord(ch) for ch in s) % m


def polynomial_string_hash(s: str, m: int, base: int = 31) -> int:
    """Good string hash: treat the characters as digits of a base-31 number.

    h = s[0]*base^(n-1) + s[1]*base^(n-2) + ... + s[n-1]   (mod m)

    Computed with Horner's rule, taking ``% m`` at every step so the
    intermediate numbers stay small.  Character order now matters.
    """
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % m
    return h


def hash_index(key: Hashable, m: int) -> int:
    """Map any hashable Python object to an index in range(m).

    ``hash()`` can return negative numbers, but Python's ``%`` with a
    positive m always gives a result in 0..m-1, so no abs() is needed.
    """
    return hash(key) % m


def load_factor(num_records: int, num_slots: int) -> float:
    """lambda = number of records in table / number of locations."""
    return num_records / num_slots


def bucket_sizes(indexes: list[int]) -> Counter[int]:
    """How many keys landed on each index (useful for comparing hashes)."""
    return Counter(indexes)


class Point:
    """A user-defined class that can be used as a dict key or set member."""

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:
        # Equal points must have equal hashes: hash the same fields __eq__ uses.
        return hash((self.x, self.y))


if __name__ == "__main__":
    # Telephone example: everyone in Toronto shares a handful of area codes.
    phones = ["(416) 555-0199", "(416) 555-2381", "(416) 562-7710",
              "(647) 555-0199", "(416) 598-4423", "(647) 512-9035"]
    first4 = [phone_hash_first4(p) for p in phones]
    last4 = [phone_hash_last4(p) for p in phones]
    assert first4 == [4165, 4165, 4165, 6475, 4165, 6475]
    assert last4 == [199, 2381, 7710, 199, 4423, 9035]
    assert len(set(first4)) == 2 and len(set(last4)) == 5
    assert all(0 <= i <= 9999 for i in first4 + last4)

    # Additive hash: anagrams always collide.  Polynomial hash: they don't.
    m = 10007
    words = ["cat", "act", "tac"]
    assert len({additive_string_hash(w, m) for w in words}) == 1
    assert len({polynomial_string_hash(w, m) for w in words}) == 3
    # Worked value: ((99*31 + 97)*31 + 116) = 98262, and 98262 % 10 == 2
    assert polynomial_string_hash("cat", 10**9) == 98262
    assert polynomial_string_hash("cat", 10) == 2
    assert polynomial_string_hash("", 10) == 0

    # Python's built-in hash():
    assert hash(42) == 42                       # small ints hash to themselves
    assert hash(-1) == -2                       # -1 is reserved as an error code in C
    assert hash(1) == hash(1.0) == hash(True)   # equal values => equal hashes
    modulus = sys.hash_info.modulus             # 2**61 - 1 on 64-bit builds
    assert hash(modulus) == 0 and hash(modulus + 5) == 5
    assert hash((1, "a")) == hash((1, "a"))     # tuples of hashables are hashable
    try:
        hash([1, 2])
        raise AssertionError("lists should be unhashable")
    except TypeError:
        pass

    # User-defined keys: equal objects hash equally, so lookups work.
    locations = {Point(1, 2): "home"}
    assert locations[Point(1, 2)] == "home" and Point(3, 4) not in locations

    class NoHash:
        def __eq__(self, other: object) -> bool:
            return True
    try:
        hash(NoHash())                          # __eq__ without __hash__
        raise AssertionError("expected TypeError")
    except TypeError:
        pass

    # hash_index always lands inside the table, even for negative hashes.
    for key in [-1, -12345, "hello", (3, 4), 2.5, None]:
        assert 0 <= hash_index(key, 7) < 7
    assert hash_index(-3, 10) == 7

    assert load_factor(0, 10) == 0.0
    assert load_factor(7, 10) == 0.7
    assert load_factor(15, 10) == 1.5           # possible with chaining

    # Distribution check: 1000 words into 101 slots.
    keys = [f"user{i}" for i in range(1000)]
    add = bucket_sizes([additive_string_hash(k, 101) for k in keys])
    poly = bucket_sizes([polynomial_string_hash(k, 101) for k in keys])
    print("largest bucket, additive hash:  ", max(add.values()))
    print("largest bucket, polynomial hash:", max(poly.values()))
    assert max(poly.values()) < max(add.values())

    print("hash_functions.py: all tests passed")
