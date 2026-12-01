---
id: implementation-list-and-nodes
title: "Implementation - List and Nodes"
sidebar_position: 25
description: "Implementation basics, what is required storage for list and nodes"
---

# Implementation - List and Nodes

A linked list is a container class. This means that the operations of a linked list are not affected by the types of data it may store. In C/C++ we would implement this using templates. In Python, we really don't have to worry about this. Our implementation will be a partial implementation of a doubly linked list with iterators. This section should be read as a guide on how to implement a linked list. It will start with ideas and diagrams then move on to show the implementation of the idea.

:::info Added for the Python edition
Python variables have no fixed type, so one `LinkedList` class can already hold ints, strings or any other object ("duck typing"). If you want a type checker such as mypy to know what a list holds, you can make the class generic: `class LinkedList(Generic[T])` with `T = TypeVar("T")`, then write `LinkedList[int]`. This is the closest Python gets to a C++ template, but it is only a hint: nothing is checked when the program runs. The tested code for this chapter uses these hints.
:::

## Linked List

A linked list object (we will call ours DList as it will be a doubly linked list; in the Python code the class is named `LinkedList`), must store at least one pointer to the first node within the linked list. However, to speed up the implementation of certain functions, it is advantageous to store a pointer to the last node also.

![](./images/inline-c7140c28d5.png)

```python
class LinkedList:
    def __init__(self) -> None:
        self.front = None
        self.back = None
```

## Nodes

A node is the object that stores the data. An instance of a linked list does not hold any nodes itself. It instead points to a set of nodes that are linked together. Each node object contains a piece of data and two pointers.

![](./images/nodedeclaration.png)

The idea of nodes are not unique to linked lists. Other container classes such as trees can also have nodes. As the lists may actually be used in conjunction with other container classes, we will want to hide our nodes. This is not just hiding the data within the node but rather hide the idea that nodes even exist at all. To do this, we will declare the node within the DList class itself. Aside from declaring data members, it is also a good idea to provide a constructor with defaults to simplify the creation of Nodes.

In Python we declare `Node` as a class nested inside `LinkedList`. Code outside the list then refers to it as `LinkedList.Node`, and the list's own methods use `self.Node`, so the name does not clash with node classes belonging to other containers. Unlike C++, Python has no `private` keyword, so we cannot truly stop outside code from using `Node`. By convention, users of the list treat the nodes as an internal detail and only work with the list's methods (and, later, its iterators). The node's `__init__` with default arguments plays the role of the C++ constructor with defaults.

:::tip

In python we use None in place of a nullptr in C++. the None is represented as a "zero" with a slash in the diagrams

:::

```python
class LinkedList:
    class Node:
        def __init__(self, data: Any, next: LinkedList.Node | None = None,
                     prev: LinkedList.Node | None = None) -> None:
            self.data = data
            self.next = next
            self.prev = prev

    def __init__(self) -> None:
        self.front = None
        self.back = None
```

:::info Added for the Python edition
The annotation `LinkedList.Node | None` reads "a node, or None". Annotations that mention the class being defined need either Python 3.14 or `from __future__ import annotations` at the top of the file (which the tested code uses). Leave the annotations out and the code works the same way.
:::

:::info

Above, you see the use of ***None*** which is python equivalent to a nullptr in C++. The ***None*** is a value to indicate that the reference refers to nothing. Any reference should always either refer to some object or it should be ***None***. Checking to see if a reference is ***None*** means you are checking to see if it refers to nothing. ***None*** is considered to be False equivalent. That is if a reference is set to ***None*** and you check that reference, it will result in False.

```python
ref = None
if(ref):
   print("reference refers to something")
else:
   print("reference refers to nothing (None)")
```

:::

:::info Added for the Python edition
Prefer `if ref is None:` / `if ref is not None:` when you mean "does this refer to nothing?". `if ref:` also treats `0`, `""` and empty containers as False, so it gives the wrong answer if a reference could point at such an object (for example, a node whose data is `0`, or a list object that defines `__len__`). `is` compares identity, and there is only one `None` object, so `is None` is both correct and fast.
:::

## Linked List Constructor

The constructor of the linked list should set up the linked list object in a manner that indicates that there are no nodes within the linked list. This is fairly simple to implement and only requires that we initialize front and back to None. In Python, the constructor is the `__init__` method.

![](./images/inline-c7140c28d5.png)

```python
class LinkedList:
    ...
    def __init__(self) -> None:
        self.front = None
        self.back = None
    ...
```

## Destructors and garbage collection

:::info Added for the Python edition
In C++ a linked list needs a destructor to `delete` every node. This section explains why Python doesn't, and what happens instead.
:::

Python manages memory for you. Every object keeps a *reference count*, the number of variables, attributes and containers that refer to it. When the count drops to zero, CPython frees the object immediately. So a Python linked list needs no destructor (`__del__`), and it is usually a mistake to write one.

A doubly linked list has a twist: neighbouring nodes refer to *each other* (`a.next is b` and `b.prev is a`). This is a *reference cycle*, so the counts never reach zero on their own, even after nothing outside the list refers to the nodes any more. CPython's *cyclic garbage collector* (the `gc` module) runs from time to time, finds groups of objects that only refer to each other, and frees them. The memory is reclaimed either way. It just may happen a little later than with a singly linked list.

If you want the nodes freed right away (for example, a list of millions of items you are finished with), give the list a `clear()` method that breaks the links:

```python
def clear(self) -> None:
    """Remove every item, breaking the links between nodes as we go."""
    curr = self.front
    while curr is not None:
        following = curr.next
        curr.next = curr.prev = None
        curr = following
    self.front = self.back = None
```

The tested file checks both behaviours with `weakref`. After `del lst` and `gc.collect()` a node is gone. After `lst.clear()` it is gone immediately, without waiting for the collector.

## Copying a linked list

:::info Added for the Python edition
C++ classes that manage nodes need a copy constructor and a copy assignment operator. This section shows the Python equivalents.
:::

In Python, `b = a` never copies anything: it makes `b` a second name for the *same* list object. Changing `b` changes `a`. To get an independent list you must make a copy explicitly. There are two kinds:

- A **shallow copy** creates new nodes but stores references to the *same* data objects. This is what `copy.copy(lst)` does (and what `values[:]` or `values.copy()` do for a built-in list).
- A **deep copy** creates new nodes *and* copies every data object (recursively). This is what `copy.deepcopy(lst)` does.

`copy.copy` calls a `__copy__` method if the class has one, and `copy.deepcopy` calls `__deepcopy__`:

```python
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
```

Here `from_iterable` builds a new list by calling `push_back` (see the next pages) for each item, and `for item in self` uses the list's iterator.

:::caution Why not rely on the default deepcopy?
Without `__deepcopy__`, `copy.deepcopy` copies the front node, then *recursively* copies its `next` node, then that node's `next`, and so on. That uses several Python stack frames per node, so it hits Python's recursion limit (1000 frames by default, see `sys.getrecursionlimit()`) once the list has only about 300 nodes, and raises `RecursionError`. The loop-based version above handles any length.
:::

```python
a = LinkedList.from_iterable([[1], [2]])
shallow = copy.copy(a)
deep = copy.deepcopy(a)
a.front.data.append(99)
print(shallow.front.data)   # [1, 99]  shares the inner lists with a
print(deep.front.data)      # [1]      has its own copies
```

The complete, tested `LinkedList` (all the methods from this and the following pages) is in `code/E-Lists/doubly_linked_list.py`.

### Practice questions

1. Draw the node/reference diagram after `lst = LinkedList(); lst.front = lst.back = LinkedList.Node(5)`.
2. Why does a doubly linked list create reference cycles, while a singly linked list does not?
3. After `b = a` and `c = copy.copy(a)`, which of `b` and `c` will see the change if you call `a.push_front(0)`? Which will see the change if you do `a.front.data.append(0)` on a list of lists?
4. Add `__slots__ = ("data", "next", "prev")` to `Node`. Try `node.colour = "red"` before and after. What changed, and why does this save memory when you have millions of nodes?
