"""Sorting with Python's built-in tools: sorted(), list.sort(), key=, reverse=.

Accompanies the "Sorting" page (added for the Python edition).
"""

from functools import cmp_to_key
from operator import attrgetter, itemgetter
from typing import NamedTuple


class Student(NamedTuple):
    name: str
    grade: str
    age: int


def by_length_then_alphabetical(words: list[str]) -> list[str]:
    """Sort words by length, breaking ties alphabetically, using a tuple key."""
    return sorted(words, key=lambda w: (len(w), w))


def compare_desc(a: int, b: int) -> int:
    """Old-style comparison function: negative if a should come first."""
    return b - a


if __name__ == "__main__":
    numbers = [5, 2, 9, 1, 5, 6]

    # sorted() returns a NEW list and leaves the original alone
    result = sorted(numbers)
    print(result)                 # [1, 2, 5, 5, 6, 9]
    print(numbers)                # [5, 2, 9, 1, 5, 6]
    assert result == [1, 2, 5, 5, 6, 9]
    assert numbers == [5, 2, 9, 1, 5, 6]

    # list.sort() sorts IN PLACE and returns None
    returned = numbers.sort()
    print(numbers)                # [1, 2, 5, 5, 6, 9]
    assert numbers == [1, 2, 5, 5, 6, 9]
    assert returned is None

    # descending order
    assert sorted([3, 1, 2], reverse=True) == [3, 2, 1]

    # sorted() accepts any iterable
    assert sorted("banana") == ["a", "a", "a", "b", "n", "n"]
    assert sorted({3, 1, 2}) == [1, 2, 3]
    assert sorted({"b": 1, "a": 2}) == ["a", "b"]          # sorts the keys

    # key= : sort by a computed value
    words = ["banana", "Apple", "cherry", "fig", "date"]
    print(sorted(words))                    # ['Apple', 'banana', 'cherry', 'date', 'fig']
    print(sorted(words, key=str.lower))     # ['Apple', 'banana', 'cherry', 'date', 'fig']
    print(sorted(words, key=len))           # ['fig', 'date', 'Apple', 'banana', 'cherry']
    assert sorted(["b", "C", "a"]) == ["C", "a", "b"]        # uppercase sorts first
    assert sorted(["b", "C", "a"], key=str.lower) == ["a", "b", "C"]
    assert sorted(words, key=len) == ["fig", "date", "Apple", "banana", "cherry"]
    assert by_length_then_alphabetical(["bb", "a", "ab", "c"]) == ["a", "c", "ab", "bb"]

    # sorting records
    students = [
        Student("dave", "B", 10),
        Student("jane", "A", 12),
        Student("john", "A", 15),
        Student("emma", "B", 12),
    ]
    by_age = sorted(students, key=attrgetter("age"))
    assert [s.name for s in by_age] == ["dave", "jane", "emma", "john"]

    # stability: equal keys keep their original order (jane before emma, both 12)
    # so we can sort by a secondary key first, then by the primary key
    by_grade_then_age = sorted(sorted(students, key=attrgetter("age")), key=attrgetter("grade"))
    assert [s.name for s in by_grade_then_age] == ["jane", "john", "dave", "emma"]
    # ...which gives the same result as one sort with a tuple key
    assert by_grade_then_age == sorted(students, key=attrgetter("grade", "age"))

    # mixed directions: grade ascending, age descending (negate the number)
    mixed = sorted(students, key=lambda s: (s.grade, -s.age))
    assert [s.name for s in mixed] == ["john", "jane", "emma", "dave"]

    pairs = [("b", 2), ("a", 2), ("c", 1)]
    assert sorted(pairs, key=itemgetter(1)) == [("c", 1), ("b", 2), ("a", 2)]

    # cmp_to_key adapts an old-style comparison function
    assert sorted([3, 1, 2], key=cmp_to_key(compare_desc)) == [3, 2, 1]

    # values that cannot be compared raise TypeError
    try:
        sorted([1, "two", 3])
    except TypeError:
        pass
    else:
        raise AssertionError("expected TypeError")

    print("All built-in sorting tests passed.")
