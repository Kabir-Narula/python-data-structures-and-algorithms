"""Python's iterator protocol (Implementation - Iterators page).

Covers:
- what a ``for`` loop does behind the scenes (iter(), next(), StopIteration),
- writing an iterator class by hand (__iter__ / __next__),
- an explicit iterator class for our doubly linked list,
- the generator version that LinkedList.__iter__ actually uses.
"""

from __future__ import annotations

from typing import Any, Iterator

from doubly_linked_list import LinkedList


def print_all(container: Any) -> list[str]:
    """Print every value in any iterable container; return the printed lines."""
    lines = []
    for value in container:
        print(value)
        lines.append(str(value))
    return lines


def print_all_by_hand(container: Any) -> list[str]:
    """Exactly what the for loop in print_all() does behind the scenes."""
    lines = []
    it = iter(container)            # calls container.__iter__()
    while True:
        try:
            value = next(it)        # calls it.__next__()
        except StopIteration:       # raised when there is nothing left
            break
        print(value)
        lines.append(str(value))
    return lines


class Countdown:
    """An iterator class: counts down from ``start`` to 1."""

    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self) -> Countdown:
        return self                 # an iterator is its own iterable

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def countdown(start: int) -> Iterator[int]:
    """The same countdown written as a generator function."""
    while start > 0:
        yield start
        start -= 1


class LinkedListIterator:
    """Walks a LinkedList from front to back, one node at a time."""

    def __init__(self, first_node: LinkedList.Node | None) -> None:
        self._curr = first_node

    def __iter__(self) -> LinkedListIterator:
        return self

    def __next__(self) -> Any:
        if self._curr is None:
            raise StopIteration
        value = self._curr.data
        self._curr = self._curr.next
        return value


class LinkedListV1(LinkedList):
    """LinkedList whose __iter__ returns a hand-written iterator object."""

    def __iter__(self) -> LinkedListIterator:
        return LinkedListIterator(self.front)


if __name__ == "__main__":
    from collections import deque

    # the same loop works for any container: list, deque, tuple, our list...
    data = [2.5, 1.3, 6.4]
    expected = ["2.5", "1.3", "6.4"]
    for container in (data, deque(data), tuple(data), LinkedList.from_iterable(data)):
        assert print_all(container) == expected
        assert print_all_by_hand(container) == expected

    # hand-written iterator class
    assert list(Countdown(3)) == [3, 2, 1]
    assert list(Countdown(0)) == []
    c = Countdown(2)
    assert next(c) == 2 and next(c) == 1
    try:
        next(c)
    except StopIteration:
        pass
    else:
        raise AssertionError("expected StopIteration")
    assert list(c) == []            # an exhausted iterator stays exhausted

    # generator version behaves identically
    assert list(countdown(3)) == [3, 2, 1] and list(countdown(0)) == []
    g = countdown(1)
    assert iter(g) is g and next(g) == 1

    # explicit iterator class for the linked list
    v1 = LinkedListV1.from_iterable([1, 2, 3])
    assert list(v1) == [1, 2, 3]
    assert [x * 10 for x in v1] == [10, 20, 30]
    assert sum(v1) == 6 and max(v1) == 3 and 2 in v1
    assert list(LinkedListV1()) == []

    # every call to iter() on the LIST gives a fresh, independent iterator
    lst = LinkedList.from_iterable("ab")
    pairs = [(x, y) for x in lst for y in lst]
    assert pairs == [("a", "a"), ("a", "b"), ("b", "a"), ("b", "b")]
    it1, it2 = iter(lst), iter(lst)
    assert next(it1) == "a" and next(it1) == "b" and next(it2) == "a"

    # builtins that consume iterables work on our list for free
    lst = LinkedList.from_iterable([3, 1, 2])
    assert sorted(lst) == [1, 2, 3]
    assert list(enumerate(lst)) == [(0, 3), (1, 1), (2, 2)]
    assert list(zip(lst, reversed(lst))) == [(3, 2), (1, 1), (2, 3)]
    a, b, c = lst                     # unpacking uses iteration too
    assert (a, b, c) == (3, 1, 2)

    print("All iterator protocol tests passed.")
