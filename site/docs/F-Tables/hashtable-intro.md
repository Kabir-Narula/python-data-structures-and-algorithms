---
id: hashtable-intro
title: "Hash Tables"
sidebar_position: 32
description: "An introduction to hash tables and hashing"
---

# Hash Tables

A hash table uses the key of each record to determine the location in an array structure. To do this, the key is passed into a hash function which will then return a numeric value based on the key.

## Hash Functions

A hash function must be designed so that given a certain key it will always return the same numeric value. Furthermore, the hash function will ideally distribute all possible keys in the keyspace uniformly over all possible locations.

For example suppose that we wanted to create a table for storing customer information at store. For the key, a customer's telephone number is used. The table can hold up to 10,000 records and thus valid indexes for an array of that size would be \[0 - 9999\]

Telephone numbers are 10 digits (###) ###-####

The first 3 of which is an area code.

Now, if your hash function was: use the first 4 digits of the phone number (area code + first digit of number) that hash function would not be very good because most people in the same area would have the same area code. Most people in the Toronto for example have area code of 416 or 647... so there would be very little variation in the records. However the last 4 digits of a phone number is much more likely to be different between users (though certainly not unique).

Generally speaking a good hash function should be:

- uniform (all indices are equally likely for the given set of possible keys)
- random (not predictable)

### Example: the telephone hash in Python

:::info Added for the Python edition
This section turns the telephone number example into code.
:::

```python
def phone_hash_first4(phone: str) -> int:
    """Bad hash: area code + first digit. Index range 0-9999."""
    digits = "".join(ch for ch in phone if ch.isdigit())
    return int(digits[:4])


def phone_hash_last4(phone: str) -> int:
    """Better hash: last 4 digits. Index range 0-9999."""
    digits = "".join(ch for ch in phone if ch.isdigit())
    return int(digits[-4:])
```

For the six numbers `(416) 555-0199`, `(416) 555-2381`, `(416) 562-7710`, `(647) 555-0199`, `(416) 598-4423` and `(647) 512-9035`, the first-4-digits hash produces only 2 different indexes (4165 and 6475), while the last-4-digits hash produces 5 different indexes (199, 2381, 7710, 4423 and 9035).

### Example: hashing strings

:::info Added for the Python edition
This section shows a bad and a good hash function for string keys.
:::

Keys are often strings, so we need a way to turn a string into a number. A tempting idea is to add up the character codes. This is a poor hash function: every anagram ("cat", "act", "tac") gets the same value, and short strings can only produce small sums, so many indexes are never used.

```python
def additive_string_hash(s: str, m: int) -> int:
    """Bad string hash: add up the character codes.

    Every anagram ("cat", "act", "tac") gets the same index, and short
    strings can only reach small sums, so keys are not spread out.
    """
    return sum(ord(ch) for ch in s) % m
```

A much better approach treats the characters as the digits of a number in some base (31 is a common choice), so that the position of each character matters:

$$
h(s) = \left( s_0 \cdot 31^{n-1} + s_1 \cdot 31^{n-2} + \dots + s_{n-1} \right) \bmod m
$$

Using Horner's rule, this can be computed in one pass. Taking `% m` at every step keeps the numbers small and gives the same answer:

```python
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
```

For example, with `ord('c') = 99`, `ord('a') = 97` and `ord('t') = 116`, the hash of "cat" is $(99 \cdot 31 + 97) \cdot 31 + 116 = 98262$, so in a table with 10 slots "cat" goes to index $98262 \bmod 10 = 2$. When 1000 keys `"user0"` to `"user999"` are hashed into 101 slots, the largest bucket has 71 keys with the additive hash but only 13 with the polynomial hash.

### Python's built-in `hash()`

:::info Added for the Python edition
This section explains how Python computes hash values for its own `dict` and `set`.
:::

Python provides a hash function for every hashable object through the built-in `hash()`. To turn it into an index for a table with `m` slots, use `hash(key) % m`. `hash()` can return a negative number, but Python's `%` operator with a positive `m` always gives a result between `0` and `m - 1`, so no `abs()` is needed.

```python
def hash_index(key: Hashable, m: int) -> int:
    """Map any hashable Python object to an index in range(m).

    ``hash()`` can return negative numbers, but Python's ``%`` with a
    positive m always gives a result in 0..m-1, so no abs() is needed.
    """
    return hash(key) % m
```

Some things worth knowing about `hash()`:

- **Integers** hash to themselves when they are small: `hash(42) == 42`. Large integers are reduced modulo the prime $2^{61}-1$ on 64-bit builds (`sys.hash_info.modulus`). The one oddity is `hash(-1) == -2`, because CPython uses -1 internally to signal an error.
- **Equal values have equal hashes**, even across types: `hash(1) == hash(1.0) == hash(True)`. This is required, because `1`, `1.0` and `True` are equal and so must find the same dictionary entry.
- **Strings and bytes** are hashed with SipHash (`sys.hash_info.algorithm` is `'siphash13'` in recent versions) using a random seed chosen when Python starts. Running `python -c "print(hash('abc'))"` twice prints two different numbers. This "hash randomization" stops attackers from sending many keys that are known to collide (a hash flooding denial-of-service attack). The consequence for you: never save hash values to a file or rely on them being the same in the next run. You can fix the seed with the `PYTHONHASHSEED` environment variable when debugging.
- **Mutable built-in types** (`list`, `dict`, `set`) are unhashable and raise `TypeError`. If a key could change after it was inserted, its hash would change too and the table would look in the wrong place. Tuples are hashable if everything inside them is hashable.
- **Your own classes** are hashable by identity by default. If you define `__eq__` to compare by value, you must also define `__hash__` so that equal objects hash equally (defining `__eq__` alone makes the class unhashable). The usual way is to hash a tuple of the same fields `__eq__` compares:

```python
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
```

A `@dataclass(frozen=True)` generates matching `__eq__` and `__hash__` methods for you. All of the code in this section is in `code/F-Tables/hash_functions.py`.

## Load Factor

The load factor denoted by the symbol $\lambda$ (pronounced lambda) measures the fullness of the hash table. It is calculated by the formula:

$$
\lambda = {\text{number of records in table} \over \text{number of locations}}
$$

:::info Added for the Python edition
This note shows typical load factor limits used in practice.
:::

For example, 7 records in a table with 10 locations gives $\lambda = 7/10 = 0.7$. Real hash tables keep $\lambda$ below a chosen limit by allocating a bigger array and re-inserting every record (rehashing) when the limit is reached. Common limits are about 0.75 for chaining (Java's `HashMap`) and at most 2/3 for open addressing (CPython's `dict` resizes when two thirds of its slots are in use). The next two pages show why the load factor controls how fast a hash table is.

## Collisions

### The pigeon hole principle

Suppose you had n mailboxes and m letters where m \> n (more letters than mailboxes). If you were to place all the letters into the available mailboxes, there would be at least one mailbox with at least 2 letters in it. This is the pigeon hole principle.

This is effectively what the situation is with our hash function and keys. The number of mailboxes we have is n (capacity of array). The total number of possible keys is m. Typically, the total number of possible keys is bigger than the capacity of the array. (usually significantly bigger). Based on the pigeon hole principle, it means that we will have situations where at two keys will get hashed into the same hash index.

When two keys have the same hash index you have a ***collision***. Generally speaking, collisions are unavoidable. The key is to have a method of resolving them when they do happen. The rest of this chapter look at different ways to deal with collisions.

## Practice questions

:::info Added for the Python edition
These questions let you check your understanding of this page.
:::

1. A table has 13 slots and uses `additive_string_hash`. Which index do "stop", "pots" and "tops" go to? What does this tell you about the hash function?
2. Why is it a bad idea to use a list as a dictionary key, even if Python allowed it?
3. A table with 1000 slots holds 750 records. What is its load factor? How many more records can it take before the load factor reaches 0.9?
4. What does `-7 % 10` evaluate to in Python? Why does this matter when computing `hash(key) % m`?

:::tip Answers
1. All three are anagrams, so they have the same character sum (115 + 116 + 111 + 112 = 454) and all go to index 454 % 13 = 12. The hash ignores character order, so anagrams always collide.
2. A list can be changed after it is inserted. Its hash would then change, and a search would look in a different slot from where the record was stored, so the record would be "lost".
3. $\lambda = 750/1000 = 0.75$. A load factor of 0.9 means 900 records, so 150 more.
4. `3`. In Python the result of `%` has the same sign as the divisor, so a negative hash still gives a valid index. (In C, C++ and Java, `-7 % 10` is `-7`, which is why code in those languages often needs `abs()` or an extra adjustment.)
:::
