"""Doubly linked list WITH front and back sentinel nodes (Modification - Sentinel Nodes).

Same interface as doubly_linked_list.py, but every operation is written
without special cases: the sentinels guarantee that every real node always
has a node before it and a node after it, so we never follow a None link.
"""

from __future__ import annotations

import copy
from typing import Any, Generic, Iterable, Iterator as PyIterator, TypeVar

T = TypeVar("T")


class LinkedList(Generic[T]):
    """A doubly linked list with a front sentinel and a back sentinel."""

    class Node:
        def __init__(self, data: Any, next: LinkedList.Node | None = None,
                     prev: LinkedList.Node | None = None) -> None:
            self.data = data
            self.next = next
            self.prev = prev

    class ConstIterator:
        """Read-only position. end() is the back sentinel, so a node is enough:
        retreating from end() simply follows the back sentinel's prev link."""

        def __init__(self, curr: LinkedList.Node | None = None) -> None:
            self._curr = curr

        def advance(self) -> LinkedList.ConstIterator:
            self._curr = self._curr.next
            return self

        def retreat(self) -> LinkedList.ConstIterator:
            self._curr = self._curr.prev
            return self

        @property
        def data(self) -> Any:
            return self._curr.data

        def copy(self) -> LinkedList.ConstIterator:
            return type(self)(self._curr)

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, LinkedList.ConstIterator):
                return NotImplemented
            return self._curr is other._curr

    class Iterator(ConstIterator):
        @property
        def data(self) -> Any:
            return self._curr.data

        @data.setter
        def data(self, value: Any) -> None:
            self._curr.data = value

    def __init__(self) -> None:
        self.front = self.Node(None)
        self.back = self.Node(None, None, self.front)
        self.front.next = self.back

    @classmethod
    def from_iterable(cls, iterable: Iterable[T]) -> LinkedList[T]:
        new_list = cls()
        for item in iterable:
            new_list.push_back(item)
        return new_list

    # ----- adding and removing at the ends: no special cases ---------------

    def push_front(self, data: T) -> None:
        nn = self.Node(data, self.front.next, self.front)
        self.front.next.prev = nn
        self.front.next = nn

    def pop_front(self) -> None:
        if self.front.next is not self.back:
            rm = self.front.next
            rm.next.prev = rm.prev
            rm.prev.next = rm.next
            del rm

    def push_back(self, data: T) -> None:
        nn = self.Node(data, self.back, self.back.prev)
        self.back.prev.next = nn
        self.back.prev = nn

    def pop_back(self) -> None:
        if self.back.prev is not self.front:
            rm = self.back.prev
            rm.next.prev = rm.prev
            rm.prev.next = rm.next
            del rm

    # ----- size and traversal ------------------------------------------------

    def is_empty(self) -> bool:
        return self.front.next is self.back

    def __bool__(self) -> bool:
        return self.front.next is not self.back

    def __len__(self) -> int:
        count = 0
        curr = self.front.next
        while curr is not self.back:
            count += 1
            curr = curr.next
        return count

    def __iter__(self) -> PyIterator[T]:
        curr = self.front.next
        while curr is not self.back:
            yield curr.data
            curr = curr.next

    def __reversed__(self) -> PyIterator[T]:
        curr = self.back.prev
        while curr is not self.front:
            yield curr.data
            curr = curr.prev

    def __contains__(self, value: object) -> bool:
        return self.search(value) != self.end()

    def __repr__(self) -> str:
        return f"LinkedList({list(self)!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LinkedList):
            return NotImplemented
        return list(self) == list(other)

    # ----- iterators -----------------------------------------------------------

    def cbegin(self) -> ConstIterator:
        return self.ConstIterator(self.front.next)

    def cend(self) -> ConstIterator:
        return self.ConstIterator(self.back)

    def begin(self) -> Iterator:
        return self.Iterator(self.front.next)

    def end(self) -> Iterator:
        return self.Iterator(self.back)

    def search(self, value: object) -> Iterator:
        curr = self.front.next
        while curr is not self.back and curr.data != value:
            curr = curr.next
        return self.Iterator(curr)

    def insert(self, it: ConstIterator, data: T) -> Iterator:
        """Insert ``data`` just before ``it``. Same three steps as push_front."""
        after = it._curr
        nn = self.Node(data, after, after.prev)
        after.prev.next = nn
        after.prev = nn
        return self.Iterator(nn)

    def erase(self, it: ConstIterator) -> Iterator:
        """Remove the item at ``it``; return an iterator to the item after it."""
        rm = it._curr
        if rm is self.back or rm is self.front:
            raise IndexError("cannot erase a sentinel")
        rm.next.prev = rm.prev
        rm.prev.next = rm.next
        following = rm.next
        rm.next = rm.prev = None
        return self.Iterator(following)

    def erase_range(self, first: ConstIterator, last: ConstIterator) -> Iterator:
        it = self.Iterator(first._curr)
        while it != last:
            it = self.erase(it)
        return it

    # ----- clearing and copying ------------------------------------------------

    def clear(self) -> None:
        curr = self.front.next
        while curr is not self.back:
            following = curr.next
            curr.next = curr.prev = None
            curr = following
        self.front.next = self.back
        self.back.prev = self.front

    def copy(self) -> LinkedList[T]:
        return type(self).from_iterable(self)

    __copy__ = copy

    def __deepcopy__(self, memo: dict) -> LinkedList[T]:
        new_list = type(self)()
        memo[id(self)] = new_list
        for item in self:
            new_list.push_back(copy.deepcopy(item, memo))
        return new_list


def check_links(lst: LinkedList) -> None:
    """Assert the sentinels are in place and every next/prev pair agrees."""
    assert lst.front.prev is None and lst.back.next is None
    curr = lst.front
    while curr is not lst.back:
        assert curr.next.prev is curr
        curr = curr.next


if __name__ == "__main__":
    # --- an empty list already has two nodes ---
    lst = LinkedList()
    assert lst.front.next is lst.back and lst.back.prev is lst.front
    assert lst.front.data is None and lst.back.data is None
    assert lst.is_empty() and not lst and len(lst) == 0
    assert list(lst) == [] and list(reversed(lst)) == []
    lst.pop_front()                      # does nothing on an empty list
    lst.pop_back()
    check_links(lst)
    assert lst.begin() == lst.end()

    # --- push_front: empty list and general case use the same code ---
    lst.push_front(1)
    assert list(lst) == [1]
    lst.push_front(2)
    lst.push_front(3)
    assert list(lst) == [3, 2, 1]
    check_links(lst)

    # --- pop_front: general case and the only node left ---
    lst.pop_front()
    lst.pop_front()
    assert list(lst) == [1]
    lst.pop_front()
    assert lst.is_empty()
    check_links(lst)

    # --- push_back / pop_back ---
    for x in "abc":
        lst.push_back(x)
    assert list(lst) == ["a", "b", "c"] and list(reversed(lst)) == ["c", "b", "a"]
    lst.pop_back()
    assert list(lst) == ["a", "b"] and len(lst) == 2
    lst.pop_back()
    lst.pop_back()
    assert lst.is_empty()
    check_links(lst)

    # --- iterators ---
    lst = LinkedList.from_iterable([1, 2, 3])
    it = lst.end()
    assert it.retreat().data == 3          # from end() straight to the last item
    assert it.advance() == lst.end()
    it = lst.begin()
    it.data = 10
    assert list(lst) == [10, 2, 3]
    try:
        lst.cbegin().data = 0
    except AttributeError:
        pass
    else:
        raise AssertionError("ConstIterator should be read-only")
    assert isinstance(lst.begin(), LinkedList.ConstIterator)

    # --- search, insert, erase ---
    assert lst.search(2).data == 2 and lst.search(7) == lst.end()
    assert 3 in lst and 7 not in lst
    lst.insert(lst.begin(), 0)
    lst.insert(lst.end(), 4)
    lst.insert(lst.search(3), 2.5)
    assert list(lst) == [0, 10, 2, 2.5, 3, 4]
    check_links(lst)
    it = lst.erase(lst.search(2.5))
    assert it.data == 3
    lst.erase(lst.begin())
    assert lst.erase(lst.search(4)) == lst.end()
    assert list(lst) == [10, 2, 3]
    check_links(lst)
    try:
        lst.erase(lst.end())
    except IndexError:
        pass
    else:
        raise AssertionError("erasing end() should fail")

    e = LinkedList()
    e.insert(e.begin(), "x")           # begin() == end() on an empty list
    assert list(e) == ["x"]
    e.erase(e.begin())
    assert e.is_empty()
    check_links(e)

    lst = LinkedList.from_iterable(range(10))
    assert lst.erase_range(lst.search(3), lst.search(8)).data == 8
    assert list(lst) == [0, 1, 2, 8, 9]
    lst.erase_range(lst.begin(), lst.end())
    assert lst.is_empty()
    check_links(lst)

    # --- clear, copy, deepcopy ---
    lst = LinkedList.from_iterable([[1], [2]])
    shallow, deep = copy.copy(lst), copy.deepcopy(lst)
    lst.front.next.data.append(9)
    assert shallow == LinkedList.from_iterable([[1, 9], [2]])
    assert deep == LinkedList.from_iterable([[1], [2]])
    big = LinkedList.from_iterable(range(10_000))
    assert copy.deepcopy(big) == big
    big.clear()
    assert big.is_empty()
    check_links(big)

    # --- must behave exactly like the non-sentinel version ---
    import random
    import doubly_linked_list as plain

    rng = random.Random(1)
    a, b, ref = LinkedList(), plain.LinkedList(), []
    for _ in range(2000):
        op = rng.randrange(4)
        v = rng.randrange(100)
        if op == 0:
            a.push_front(v); b.push_front(v); ref.insert(0, v)
        elif op == 1:
            a.push_back(v); b.push_back(v); ref.append(v)
        elif op == 2:
            a.pop_front(); b.pop_front()
            if ref:
                ref.pop(0)
        else:
            a.pop_back(); b.pop_back()
            if ref:
                ref.pop()
        assert list(a) == list(b) == ref
    check_links(a)
    plain.check_links(b)

    print("All sentinel linked list tests passed.")
