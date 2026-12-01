---
id: implementation-iterators
title: "Implementation - Iterators"
sidebar_position: 29
description: "Iterators are objects that are used to traverse and access data within a container class without exposing the internal structure of the container."
---

# Implementation - Iterators

Iterators are objects that are used to traverse and access data within a container class without exposing the internal structure of the container.

Consider the following typical usage for an iterator for a container (like list) in Python:

```python
def print_all(container: Any) -> list[str]:
    """Print every value in any iterable container; return the printed lines."""
    lines = []
    for value in container:
        print(value)
        lines.append(str(value))
    return lines
```

The for loop in the above code sample prints out every value within container. There is no need for the user to actually know what container is. We could pass a `list`, a `tuple`, a `collections.deque` or our own `LinkedList` (or some other container class) and the for loop for printing every value would not look different. We don't need to know that our `LinkedList` is basically a linked list or that `list` is essentially an array... the iterators define a way for us to access every piece of data within the container class.

In this section we will look at how to implement an iterator for our linked lists.

:::info Added for the Python edition
This page builds two kinds of iterator. The first half builds *position* iterators (`begin()`, `end()`, `advance()`, `retreat()`), modelled on the C++ standard library that the original notes follow. They mark a place in the list, so they can also be used to insert and erase items. The second half shows Python's own *iterator protocol* (`__iter__`, `__next__`, `StopIteration` and generators), which is what makes the `for` loop above work.
:::

## ConstIterator vs Iterator

Firstly, we need to be aware that we have two different iterators that we will need to implement: a `ConstIterator` and an `Iterator`. We need to understand what the difference is. A `ConstIterator` does not allow the modification of the data within the container while an `Iterator` does.

In C++, when you pass a container to a function you can mark the reference `const`, and the function can then only walk through the container with a const iterator. Python has no `const`: every function receives a reference to the very same list object and could change it. A read-only iterator is still useful, though. It makes the intent clear, and it turns an accidental assignment through the iterator into an error. Furthermore, you must be able to use an `Iterator` anywhere a `ConstIterator` is expected, but not the other way around.

## Iterator Functionality

The iterators we will write will support the following functionality:

- `advance()` (makes iterator point to next piece of data; this is `operator++` in C++)
- `retreat()` (makes iterator point at previous piece of data; this is `operator--` in C++)
- `data` (accesses the data the iterator refers to; this is the dereference `operator*` in C++)
- `==` (compares two iterators, returns True if they refer to the same piece of data)
- `!=` (compares two iterators, returns True if they do not refer to the same piece of data)

In Python, `==` calls the `__eq__` method. We only need to write `__eq__`: Python automatically makes `!=` return the opposite of `__eq__`.

We also need to add functions to the linked list class so that it will return iterators to the first piece of data within the list as well as one past the last item the list (begin() and end())

To allow an `Iterator` to be used wherever a `ConstIterator` is expected (but not the other way around) we will create a heirarchy where `ConstIterator` is the base class and `Iterator` is the derived class. An `Iterator` then *is a* `ConstIterator` (`isinstance(it, LinkedList.ConstIterator)` is True), but a `ConstIterator` is not an `Iterator`. Furthermore, we will also declare these iterators inside the linked list class itself, as nested classes, so they are named `LinkedList.ConstIterator` and `LinkedList.Iterator`.

## Default Constructors

Both the `Iterator` and `ConstIterator` class can be created with no arguments, which sets the iterator to a safe state where it refers to nothing.

```python
class LinkedList:
    ...
    class ConstIterator:
        def __init__(self, curr=None, the_list=None): ...
        def advance(self): ...       # ++
        def retreat(self): ...       # --
        @property
        def data(self): ...          # read-only access to the data
        def __eq__(self, other): ... # == (and therefore !=)

    class Iterator(ConstIterator):
        @property
        def data(self): ...          # read access...
        @data.setter
        def data(self, value): ...   # ...and write access

    def cbegin(self): ...
    def cend(self): ...
    def begin(self): ...
    def end(self): ...
    ...
```

## Friends

In C++, even though the iterator classes are part of DList, DList would not have access to their private members, so DList must be declared a *friend* of each iterator. Python has no `private` members and no `friend` declarations. Instead, a leading underscore (`self._curr`) is the convention for "internal: not for users of the class". The `LinkedList` methods that work closely with the iterators (such as `insert` and `erase` below) may read `it._curr`, because the list and its iterators are written together as one unit. Code that *uses* the list should not.

## begin()/cbegin() and end()/cend()

***begin()/cbegin()*** returns an Iterator/ConstIterator that refers to the first piece of data in the container. In this case this is the node referred to by front. ***end()/cend()*** returns an Iterator/ConstIterator to the item that follows the last piece of data in the container. In this case, it would be None.

:::warning

***end()*** does not return iterator to last item. It returns an iterator to whatever is ***AFTER*** the last item

:::

This is the same "one past the end" idea as Python's `range(0, n)` and slices like `values[a:b]`: the stop position is *not* included.

## Accessing the data (dereference)

In C++ the dereference operator `*` is how we access the data within each node. Python has no dereference operator, so our iterators provide a `data` property instead. There are two versions. `ConstIterator.data` can only be read. `Iterator.data` can also be assigned to (`it.data = 5`), which replaces the data stored in the node. Only the `Iterator` (not `ConstIterator`) allows this.

:::info Added for the Python edition
`it.data` gives you the stored object itself, not a copy. If that object is mutable (for example, a list), code holding a `ConstIterator` can still change it in place, e.g. `it.data.append(1)`. "Read-only" only stops the iterator from replacing *which* object the node stores. Python has no direct equivalent of C++'s "const reference" to the object itself.
:::

## Increment and Decrement (advance and retreat)

C++ has both prefix and postfix versions of `++` and `--`. `++` makes the operand point to the "next" item (one closer to the end) in the list. `--` makes the operand point to the "previous" item (one closer to the beginning of the list). Both the prefix and postfix versions of the operators do the same thing to the operand. The difference is in what is returned. In the prefix version of the operator, the operator returns an iterator that refers to the same object as the operand. In the postfix versions of the operator, the operator returns an iterator to the object the operand pointed at before it was altered.

:::info

prefix and postfix refers to the position of the operator with respect to the operand

- ***pre***fix - operator comes before (pre) the operand (`++x` or `--x`)
- ***post***fix - operator comes after (post) the operand (`x++` or `x--`)

:::

Python has no `++` or `--` operators at all. Our `advance()` and `retreat()` methods behave like the prefix versions: they move the iterator and return the iterator itself, so calls can be chained (`it.advance().advance()`). For the postfix behaviour, make a copy of the iterator first:

```python
old = it.copy()     # remember where we were (like x++ returning the old position)
it.advance()
```

:::caution
`++x` is legal Python, but it does **not** increment `x`. Python reads it as `+(+x)`, two unary plus signs, and the value is unchanged. `x++` is a syntax error. To add one to a number, write `x += 1`.
:::

## What data must we have?

It is probably pretty obvious that we will need to store a reference to a node in the iterator object. It can be used to refer to a node and access the data within the node. However, that will not be quite enough. Consider the following:

According to specs, if you did `x.advance()` followed by `x.retreat()` (`++x` followed by `--x` in C++), x should end up back where it started. Suppose initially x was referring to the last node in the list. Advancing would make x refer to end(). If you then retreated you should be able to get back to the last node. To support this in your implementation you must store enough information to get back to the last node after you hit end(). Now, if all you store is a node reference, then end() would simply set that reference to None. There is no way for you to get back to any node within the list as there isn't any reference to the list or any nodes within it.

Thus, in order to allow the above to occur we will not only need a node reference but we will also need to store a reference to the LinkedList object itself. This way, we can use the list reference to find its last node.

## Private Constructors

In C++ it would be advantageous to create private constructors for the iterator that only members of DList can use, to simplify construction. Python cannot make a constructor private. Instead, `__init__` takes the node and the list as optional arguments: users call `LinkedList.ConstIterator()` with no arguments (or, much more often, get iterators from `begin()`, `end()` and so on), while the list's own methods pass in the node and `self`.

## Putting all this together

```python
class LinkedList(Generic[T]):
    ...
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

    ...

    def cbegin(self) -> ConstIterator:
        return self.ConstIterator(self.front, self)

    def cend(self) -> ConstIterator:
        return self.ConstIterator(None, self)

    def begin(self) -> Iterator:
        return self.Iterator(self.front, self)

    def end(self) -> Iterator:
        return self.Iterator(None, self)
    ...
```

Note the lack of data members in `Iterator`: `_curr` and `_list` are inherited from `ConstIterator`, and `Iterator.__init__` is inherited too. Do not create separate copies of them in the derived class, or the two could get out of sync. `Iterator` only redefines the `data` property, to add a setter. (A property has to be redefined as a whole in the subclass; Python cannot add a setter to an inherited property in place.) Two iterators are equal only if they belong to the same list *and* refer to the same node. Using `is` makes this an identity test, so two different nodes holding equal data are still different positions.

Using the iterators, C++ style:

```python
lst = LinkedList.from_iterable([1, 2, 3, 4])

it = lst.cbegin()
while it != lst.cend():          # visit every item, front to back
    print(it.data)
    it.advance()

it = lst.end()
while it != lst.begin():         # back to front, starting from end()
    print(it.retreat().data)     # 4 3 2 1

it = lst.begin()
it.data = 100                    # an Iterator can change the data
print(list(lst))                 # [100, 2, 3, 4]
lst.cbegin().data = 5            # AttributeError: a ConstIterator is read-only
```

## Python's iterator protocol

:::info Added for the Python edition
How Python's `for` loop really works, and how to make any class work with it.
:::

A Python `for` loop does not use `begin()`/`end()`. It uses two special methods:

- `iter(container)` calls `container.__iter__()`, which must return an **iterator** object.
- `next(iterator)` calls `iterator.__next__()`, which returns the next item, or raises **`StopIteration`** when there are no items left.

So these two functions do exactly the same thing:

```python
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
```

Compare this with the general iterator operations from [Implementation Concepts](./linked-list-concepts.md): `iter()` is **first**, `next()` is **next** and **currentItem** combined, and `StopIteration` is **isDone**.

An object that has `__iter__` is called an **iterable** (lists, strings, dicts, files, our linked list). An object that has `__next__` is an **iterator**. By convention, an iterator's `__iter__` returns the iterator itself, so an iterator can also be used directly in a `for` loop. Here is a complete iterator class:

```python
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


print(list(Countdown(3)))   # [3, 2, 1]
```

An iterator can only be used once. After it raises `StopIteration` it stays exhausted, and looping over it again produces nothing.

## An iterator class for the linked list

:::info Added for the Python edition
A hand-written `__next__`-style iterator for our doubly linked list.
:::

To make `for x in lst` work, `LinkedList.__iter__` must return an iterator that walks the nodes. The iterator remembers the next node to visit and moves along one `next` link per call:

```python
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
```

Each call to `iter(lst)` creates a *new* `LinkedListIterator`, so two loops over the same list (even nested loops) each get their own independent position. That is why the *list* is iterable but is not itself an iterator. Only the user-facing data comes out of `__next__`; the nodes stay hidden.

Once a class is iterable, much of Python works with it for free: `list(lst)`, `sum(lst)`, `max(lst)`, `sorted(lst)`, `enumerate(lst)`, `zip(...)`, unpacking (`a, b, c = lst`), and the `in` operator (if the class has no `__contains__`).

## Generator-based `__iter__`

:::info Added for the Python edition
The short, idiomatic way to write `__iter__` using `yield`.
:::

Writing an iterator class by hand is a lot of code. Python's **generators** do the same job with much less. A function that contains `yield` is a generator function. Calling it does not run the body; it returns a generator object, which is an iterator. Each `next()` runs the body until the next `yield`, hands out that value, and *pauses* there with all local variables kept. When the function returns, the generator raises `StopIteration` for you.

This is how `LinkedList.__iter__` is actually written in the tested code, together with `__reversed__`, which the built-in `reversed()` uses. (`PyIterator` is the type hint `typing.Iterator`, renamed on import with `from typing import Iterator as PyIterator` because `Iterator` is already the name of our nested class.)

```python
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
```

```python
lst = LinkedList.from_iterable([3, 1, 2])
print(list(lst))             # [3, 1, 2]
print(list(reversed(lst)))   # [2, 1, 3]
print(sorted(lst), sum(lst)) # [1, 2, 3] 6
```

The generator's paused local variable `curr` plays the role of `LinkedListIterator._curr`. The same trick works for any countdown, tree traversal or file reader:

```python
def countdown(start: int) -> Iterator[int]:
    """The same countdown written as a generator function."""
    while start > 0:
        yield start
        start -= 1
```

## Inserting and erasing with iterators

:::info Added for the Python edition
Using position iterators for the insert, erase and erase(a, b) operations listed in "What are Linked Lists?".
:::

Python's protocol iterators can only move forward and read. Position iterators are more powerful: they mark a place in the list, so the list can insert or remove *at that place* in $O(1)$ time, without searching again. Following the C++ standard library:

- `insert(it, data)` inserts `data` just **before** `it` and returns an iterator to the new item. Inserting before `end()` adds at the back.
- `erase(it)` removes the item at `it` and returns an iterator to the item **after** it.
- `erase_range(first, last)` removes the items from `first` up to, but not including, `last`.
- `search(value)` returns an iterator to the first item equal to `value`, or `end()` if there is none.

```python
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
```

`insert` and `erase` accept a `ConstIterator` too. Like the C++ standard library, we let a read-only iterator name a *position*, because changing the list's structure through the list's own methods is not the same as changing the data stored in a node. The special cases (first node, last node, `end()`) are exactly the ones that [sentinel nodes](./sentinels.md) remove; compare the sentinel version of these methods on that page.

Usage:

```python
lst = LinkedList.from_iterable([1, 3])
lst.insert(lst.search(3), 2)     # [1, 2, 3]
lst.insert(lst.begin(), 0)       # [0, 1, 2, 3]
lst.insert(lst.end(), 4)         # [0, 1, 2, 3, 4]

lst = LinkedList.from_iterable(range(10))
lst.erase_range(lst.search(2), lst.search(7))
print(list(lst))                 # [0, 1, 7, 8, 9]

# remove every even number in a single pass
lst = LinkedList.from_iterable(range(10))
it = lst.begin()
while it != lst.end():
    if it.data % 2 == 0:
        it = lst.erase(it)       # erase returns the next position
    else:
        it.advance()
print(list(lst))                 # [1, 3, 5, 7, 9]
```

:::caution Iterator invalidation
After `erase(it)`, the iterator `it` is *invalid*: its node is no longer in the list (`erase` even clears that node's links). Always continue from the iterator that `erase` returns, as in the loop above. In the same way, don't add or remove items while a `for` loop is iterating over a container. For Python's built-in containers this either skips items (`list`) or raises `RuntimeError` (`dict`, `set`, `deque`). If you need to remove items as you go, use the position-iterator pattern above, or build a new container instead (for example `[x for x in values if x % 2 != 0]`).
:::

## Summary: C++ iterator features and their Python equivalents

:::info Added for the Python edition
A quick reference that maps the C++ ideas from the original notes to Python.
:::

| C++ | Python (this page) | Python built-in equivalent |
|---|---|---|
| `it = c.begin()` | `it = lst.begin()` | `it = iter(c)` |
| `it != c.end()` | `it != lst.end()` | `next(it)` raising `StopIteration` |
| `++it` / `--it` | `it.advance()` / `it.retreat()` | `next(it)` (forward only) |
| `it++` | `old = it.copy(); it.advance()` | none |
| `*it` | `it.data` | the value returned by `next(it)` |
| `const_iterator` | `ConstIterator` (read-only `data`) | all protocol iterators are read-only |
| `for (auto x : c)` | `for x in lst` (uses `__iter__`) | `for x in c` |
| `rbegin()`/`rend()` | `reversed(lst)` (uses `__reversed__`) | `reversed(c)` |
| `c.insert(it, x)` / `c.erase(it)` | `lst.insert(it, x)` / `lst.erase(it)` | `values.insert(i, x)` / `del values[i]` (by index) |

The complete, tested code is in `code/E-Lists/doubly_linked_list.py` (the list and its position iterators) and `code/E-Lists/iterator_protocol.py` (the protocol examples on this page).

### Practice questions

1. Without running it, what does this print? `it = iter([1, 2]); print(list(it), list(it))`
2. Write a generator method `items_between(self, low, high)` that yields every item `x` in the list with `low <= x <= high`.
3. Add `rbegin()`/`rend()`-style behaviour by writing a `ReverseIterator(ConstIterator)` whose `advance()` moves to the *previous* node.
4. Why does `ConstIterator` store a reference to the list, while the sentinel version's iterator (see `code/E-Lists/sentinel_linked_list.py`) does not need one?
5. Rewrite `LinkedListIterator` so that it walks the list backwards, then replace it with a three-line generator.
