"""Doubly linked list WITHOUT sentinel nodes, used throughout the Lists chapter.

Covers:
- the list object and its nested Node class (Implementation - List and Nodes),
- push_front / pop_front exactly as developed on the push_front and pop_front
  page, plus the mirror-image push_back / pop_back,
- ConstIterator / Iterator classes with begin()/end()/cbegin()/cend()
  (Implementation - Iterators),
- Python's iterator protocol via generator-based __iter__ / __reversed__,
- len, search, insert, erase and erase of a range using iterators,
- copying (shallow and deep) and how Python's garbage collector replaces a
  C++ destructor.
"""

from __future__ import annotations

import copy
from typing import Any, Generic, Iterable, Iterator as PyIterator, TypeVar

T = TypeVar("T")


class LinkedList(Generic[T]):
    """A doubly linked list that tracks its first (front) and last (back) node."""

    class Node:
        def __init__(self, data: Any, next: LinkedList.Node | None = None,
                     prev: LinkedList.Node | None = None) -> None:
            self.data = data
            self.next = next
            self.prev = prev

    class ConstIterator:
        """Read-only position in a LinkedList (the C++ const_iterator).

        It stores the node it refers to AND the list it belongs to. The list
        reference lets ``retreat()`` step back from end() to the last node.
        """

        def __init__(self, curr: LinkedList.Node | None = None,
                     the_list: LinkedList | None = None) -> None:
            # Called with no arguments this gives a "safe" iterator that refers
            # to nothing. LinkedList passes curr/the_list when it creates one.
            self._curr = curr
            self._list = the_list

        def advance(self) -> LinkedList.ConstIterator:
            """Move to the next item (C++ prefix ++). Returns this iterator."""
            self._curr = self._curr.next
            return self

        def retreat(self) -> LinkedList.ConstIterator:
            """Move to the previous item (C++ prefix --). Returns this iterator.

            Retreating from end() moves to the last item in the list.
            """
            if self._curr is not None:
                self._curr = self._curr.prev
            elif self._list is not None:
                self._curr = self._list.back
            return self

        @property
        def data(self) -> Any:
            """The item this iterator refers to (C++ dereference ``*it``)."""
            return self._curr.data

        def copy(self) -> LinkedList.ConstIterator:
            """Return a new iterator referring to the same position."""
            return type(self)(self._curr, self._list)

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, LinkedList.ConstIterator):
                return NotImplemented
            return self._list is other._list and self._curr is other._curr

    class Iterator(ConstIterator):
        """Read-write position: like ConstIterator but ``data`` can be assigned."""

        @property
        def data(self) -> Any:
            return self._curr.data

        @data.setter
        def data(self, value: Any) -> None:
            self._curr.data = value

    def __init__(self) -> None:
        self.front = None
        self.back = None

    @classmethod
    def from_iterable(cls, iterable: Iterable[T]) -> LinkedList[T]:
        """Build a list holding the items of ``iterable`` in the same order."""
        new_list = cls()
        for item in iterable:
            new_list.push_back(item)
        return new_list

    # ----- adding and removing at the ends ---------------------------------

    def push_front(self, data: T) -> None:
        nn = self.Node(data, self.front)
        if self.front is None:
            self.back = nn
        else:
            self.front.prev = nn
        self.front = nn

    def pop_front(self) -> None:
        if self.front is not None:
            rm = self.front
            self.front = self.front.next
            if self.front is None:
                self.back = None
            else:
                self.front.prev = None
            del rm

    def push_back(self, data: T) -> None:
        nn = self.Node(data, None, self.back)
        if self.back is None:
            self.front = nn
        else:
            self.back.next = nn
        self.back = nn

    def pop_back(self) -> None:
        if self.back is not None:
            rm = self.back
            self.back = self.back.prev
            if self.back is None:
                self.front = None
            else:
                self.back.next = None
            del rm

    # ----- size and traversal ------------------------------------------------

    def is_empty(self) -> bool:
        return self.front is None

    def __bool__(self) -> bool:
        # Without this, "if my_list:" would fall back on __len__, which is O(n).
        return self.front is not None

    def __len__(self) -> int:
        """Count the nodes: O(n) because this list does not store a size."""
        count = 0
        curr = self.front
        while curr is not None:
            count += 1
            curr = curr.next
        return count

    def __iter__(self) -> PyIterator[T]:
        """Yield every item from front to back (used by ``for x in lst``)."""
        curr = self.front
        while curr is not None:
            yield curr.data
            curr = curr.next

    def __reversed__(self) -> PyIterator[T]:
        """Yield every item from back to front (used by ``reversed(lst)``)."""
        curr = self.back
        while curr is not None:
            yield curr.data
            curr = curr.prev

    def __contains__(self, value: object) -> bool:
        return self.search(value) != self.end()

    def __repr__(self) -> str:
        return f"LinkedList({list(self)!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LinkedList):
            return NotImplemented
        a, b = self.front, other.front
        while a is not None and b is not None:
            if a.data != b.data:
                return False
            a, b = a.next, b.next
        return a is None and b is None

    # ----- iterators -----------------------------------------------------------

    def cbegin(self) -> ConstIterator:
        return self.ConstIterator(self.front, self)

    def cend(self) -> ConstIterator:
        return self.ConstIterator(None, self)

    def begin(self) -> Iterator:
        return self.Iterator(self.front, self)

    def end(self) -> Iterator:
        return self.Iterator(None, self)

    def search(self, value: object) -> Iterator:
        """Return an iterator to the first node holding ``value``, else end()."""
        curr = self.front
        while curr is not None and curr.data != value:
            curr = curr.next
        return self.Iterator(curr, self)

    def insert(self, it: ConstIterator, data: T) -> Iterator:
        """Insert ``data`` just before position ``it``; return an iterator to it.

        Inserting before end() adds the item at the back of the list.
        """
        if it._list is not self:
            raise ValueError("iterator does not belong to this list")
        if it._curr is None:                 # before end(): add at the back
            self.push_back(data)
            return self.Iterator(self.back, self)
        if it._curr is self.front:           # before the first node
            self.push_front(data)
            return self.Iterator(self.front, self)
        after = it._curr
        before = after.prev
        nn = self.Node(data, after, before)
        before.next = nn
        after.prev = nn
        return self.Iterator(nn, self)

    def erase(self, it: ConstIterator) -> Iterator:
        """Remove the item at ``it``; return an iterator to the item after it.

        ``it`` must not be end(). After the call ``it`` is invalid: use the
        returned iterator instead.
        """
        if it._list is not self:
            raise ValueError("iterator does not belong to this list")
        rm = it._curr
        if rm is None:
            raise IndexError("cannot erase end()")
        if rm.prev is None:
            self.front = rm.next
        else:
            rm.prev.next = rm.next
        if rm.next is None:
            self.back = rm.prev
        else:
            rm.next.prev = rm.prev
        following = rm.next
        rm.next = rm.prev = None             # unlink so no one reaches the list through rm
        return self.Iterator(following, self)

    def erase_range(self, first: ConstIterator, last: ConstIterator) -> Iterator:
        """Remove the items from ``first`` up to, but not including, ``last``."""
        it = self.Iterator(first._curr, self)
        while it != last:
            it = self.erase(it)
        return it

    # ----- clearing and copying ------------------------------------------------

    def clear(self) -> None:
        """Remove every item, breaking the links between nodes as we go."""
        curr = self.front
        while curr is not None:
            following = curr.next
            curr.next = curr.prev = None
            curr = following
        self.front = self.back = None

    def copy(self) -> LinkedList[T]:
        """Return a new list with new nodes holding the SAME data objects."""
        return type(self).from_iterable(self)

    __copy__ = copy

    def __deepcopy__(self, memo: dict) -> LinkedList[T]:
        """Copy the nodes AND the data, iteratively.

        The default deepcopy follows node.next recursively and raises
        RecursionError once the list is a few hundred nodes long.
        """
        new_list = type(self)()
        memo[id(self)] = new_list
        for item in self:
            new_list.push_back(copy.deepcopy(item, memo))
        return new_list


def check_links(lst: LinkedList) -> None:
    """Assert that every next/prev link and the front/back references agree."""
    if lst.front is None:
        assert lst.back is None
        return
    assert lst.front.prev is None and lst.back.next is None
    curr = lst.front
    while curr.next is not None:
        assert curr.next.prev is curr
        curr = curr.next
    assert curr is lst.back


if __name__ == "__main__":
    import gc
    import weakref

    # --- None is "falsy" (List and Nodes page) ---
    ref = None
    assert not ref

    # --- empty list ---
    empty = LinkedList()
    assert empty.front is None and empty.back is None
    assert len(empty) == 0 and not empty and empty.is_empty()
    assert list(empty) == [] and list(reversed(empty)) == []
    empty.pop_front()          # popping an empty list does nothing
    empty.pop_back()
    check_links(empty)
    assert empty.begin() == empty.end()

    # --- push_front on an empty list sets both front and back ---
    lst = LinkedList()
    lst.push_front(1)
    assert lst.front is lst.back and lst.front.data == 1
    check_links(lst)

    # --- general push_front ---
    lst.push_front(2)
    lst.push_front(3)
    assert list(lst) == [3, 2, 1]
    check_links(lst)

    # --- pop_front, including removing the only node ---
    lst.pop_front()
    assert list(lst) == [2, 1]
    lst.pop_front()
    lst.pop_front()
    assert lst.front is None and lst.back is None
    check_links(lst)

    # --- push_back / pop_back ---
    lst = LinkedList()
    for x in [10, 20, 30]:
        lst.push_back(x)
    assert list(lst) == [10, 20, 30]
    assert list(reversed(lst)) == [30, 20, 10]
    assert len(lst) == 3 and bool(lst)
    lst.pop_back()
    assert list(lst) == [10, 20]
    check_links(lst)
    lst.pop_back()
    lst.pop_back()
    assert lst.is_empty()
    check_links(lst)

    # --- mixing all four ---
    lst = LinkedList.from_iterable([2, 3])
    lst.push_front(1)
    lst.push_back(4)
    assert list(lst) == [1, 2, 3, 4]
    assert repr(lst) == "LinkedList([1, 2, 3, 4])"
    check_links(lst)

    # --- iterators: begin/end, advance/retreat, data ---
    it = lst.begin()
    assert it.data == 1
    assert it.advance().data == 2          # advance returns the iterator itself
    old = it.copy()                          # "postfix ++": keep the old position
    it.advance()
    assert old.data == 2 and it.data == 3
    it.advance().advance()
    assert it == lst.end()                   # one past the last item
    assert it.retreat().data == 4            # back from end() to the last node
    assert it.advance().retreat().data == 4  # ++x then --x returns to the start

    # walking with an iterator, C++ style
    seen = []
    it = lst.cbegin()
    while it != lst.cend():
        seen.append(it.data)
        it.advance()
    assert seen == [1, 2, 3, 4]

    # walking backwards from end()
    seen = []
    it = lst.end()
    while it != lst.begin():
        seen.append(it.retreat().data)
    assert seen == [4, 3, 2, 1]

    # an Iterator can change data, a ConstIterator cannot
    it = lst.begin()
    it.data = 100
    assert list(lst) == [100, 2, 3, 4]
    it.data = 1
    try:
        lst.cbegin().data = 5
    except AttributeError:
        pass
    else:
        raise AssertionError("ConstIterator should be read-only")

    # an Iterator IS-A ConstIterator (C++: iterator -> const_iterator is allowed)
    assert isinstance(lst.begin(), LinkedList.ConstIterator)
    assert not isinstance(lst.cbegin(), LinkedList.Iterator)
    assert lst.begin() == lst.cbegin()

    # default-constructed iterators are "safe" and equal to each other
    assert LinkedList.ConstIterator() == LinkedList.Iterator()
    # iterators from different lists are never equal, even at end()
    assert LinkedList().end() != LinkedList().end()

    # --- search and "in" ---
    assert lst.search(3).data == 3
    assert lst.search(99) == lst.end()
    assert 3 in lst and 99 not in lst

    # --- insert before a position ---
    lst = LinkedList.from_iterable([1, 3])
    new_it = lst.insert(lst.search(3), 2)        # middle
    assert new_it.data == 2 and list(lst) == [1, 2, 3]
    lst.insert(lst.begin(), 0)                   # before the first item
    lst.insert(lst.end(), 4)                     # before end() = at the back
    assert list(lst) == [0, 1, 2, 3, 4]
    check_links(lst)
    e = LinkedList()
    e.insert(e.end(), "only")                    # insert into an empty list
    assert list(e) == ["only"]
    check_links(e)

    # --- erase one item ---
    it = lst.erase(lst.search(2))                # middle
    assert it.data == 3 and list(lst) == [0, 1, 3, 4]
    it = lst.erase(lst.begin())                  # first
    assert it.data == 1 and list(lst) == [1, 3, 4]
    it = lst.erase(lst.search(4))                # last
    assert it == lst.end() and list(lst) == [1, 3]
    check_links(lst)
    try:
        lst.erase(lst.end())
    except IndexError:
        pass
    else:
        raise AssertionError("erasing end() should fail")
    try:
        lst.erase(LinkedList.from_iterable([1]).begin())
    except ValueError:
        pass
    else:
        raise AssertionError("iterator from another list should be rejected")

    # erase the only item
    e.erase(e.begin())
    assert e.is_empty()
    check_links(e)

    # --- erase a range [first, last) ---
    lst = LinkedList.from_iterable(range(10))
    it = lst.erase_range(lst.search(2), lst.search(7))
    assert it.data == 7 and list(lst) == [0, 1, 7, 8, 9]
    lst.erase_range(lst.begin(), lst.end())
    assert lst.is_empty()
    check_links(lst)

    # --- remove every even number while walking with an iterator ---
    lst = LinkedList.from_iterable(range(10))
    it = lst.begin()
    while it != lst.end():
        if it.data % 2 == 0:
            it = lst.erase(it)       # erase returns the next position
        else:
            it.advance()
    assert list(lst) == [1, 3, 5, 7, 9]
    check_links(lst)

    # --- equality, copy and deepcopy ---
    a = LinkedList.from_iterable([[1], [2]])
    shallow = copy.copy(a)
    deep = copy.deepcopy(a)
    assert shallow == a == deep
    assert shallow.front is not a.front              # new nodes...
    assert shallow.front.data is a.front.data        # ...same data objects
    assert deep.front.data is not a.front.data       # deepcopy copies the data too
    a.front.data.append(99)
    assert shallow.front.data == [1, 99] and deep.front.data == [1]
    assert LinkedList.from_iterable([1, 2]) != LinkedList.from_iterable([1, 2, 3])
    big = LinkedList.from_iterable(range(10_000))
    assert copy.deepcopy(big) == big                 # no RecursionError

    # --- garbage collection: no destructor needed ---
    lst = LinkedList.from_iterable(range(100))
    probe = weakref.ref(lst.front.next)              # watch a node without keeping it alive
    del lst
    gc.collect()                                     # nodes form prev/next cycles
    assert probe() is None

    lst = LinkedList.from_iterable(range(100))
    probe = weakref.ref(lst.front.next)
    lst.clear()                                      # links broken: freed immediately
    assert probe() is None and lst.is_empty()

    print("All doubly linked list tests passed.")
