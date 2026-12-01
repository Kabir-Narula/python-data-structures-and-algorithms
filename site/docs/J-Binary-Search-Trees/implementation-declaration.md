---
id: implementation-declaration
title: "BST Implementation"
sidebar_position: 45
description: "How to declare the class/structs for a BST"
---

# BST Implementation

To implement a binary search tree, we are going to borrow some concepts from linked lists as there are some parts that are very similar. In these notes we will look a few of the functions and leave the rest as an exercise.

Similar to a linked list, A binary search tree is made up of nodes. Each node can have a left or right child, both of which could be empty trees. Empty trees are represented as `None`. The binary search tree object itself only stores a single reference (`root`) that refers to the root node of the entire tree. The data stored within the nodes must be of some type that is comparable. We will thus begin our binary search tree class declaration in a similar manner to that of a linked list. The code for each of the functions will be filled in later in this chapter.

```python
class BST:
    class Node:
        # Node's init function
        def __init__(self, data=None, left=None, right=None):
            self.data = data
            self.left = left
            self.right = right

    # BST's init function
    def __init__(self):
        self.root = None

    def insert(self, data):
        ...

    def search(self, data):
        ...

    def breadth_first_print(self):
        ...

    def inorder_print(self):
        ...

    def pre_order_print(self):
        ...
```

If you rename the data members above you actually see that its pretty similar to that of a doubly linked list... The key to the operations of a BST lies not in what data is declared, but rather how we organize the nodes. The next 2 sections of the notes we will look at the implementation of the functions listed above. In some cases a function may be written both iteratively and recursively and both versions will be looked at

## Constructor (`__init__`)

When we create our tree, we are going to start with an empty tree. Thus, our constructor (in Python, the `__init__` method) simply needs to initialize the data member to `None`.

```python
class BST:
    class Node:
        # Node's init function
        def __init__(self, data=None, left=None, right=None):
            self.data = data
            self.left = left
            self.right = right

    # BST's init function
    def __init__(self):
        self.root = None
```

A few points about how this Python code relates to how the tree works:

- **Nested `Node` class.** `Node` is declared inside `BST` because it is a detail of how the tree is implemented; code that uses the tree only calls the `BST` methods. Inside the methods a new node is created with `BST.Node(data)`. Python has no `private` keyword, so this is a convention rather than something the language enforces (a leading underscore, as in `_Node`, is the usual way to say "internal, don't use from outside").
- **References instead of pointers.** `self.left`, `self.right` and `self.root` hold *references* to `Node` objects, or `None` for an empty tree. A Python variable never contains an object directly; it always refers to one, so these attributes behave like the pointers of a linked structure, but you can't do arithmetic on them and you never dereference them explicitly (`curr.left`, not `curr->left`).
- **Any comparable data.** One `BST` class works for any type whose values can be compared with `<` and `>` (numbers, strings, tuples, dates, or your own class that defines `__lt__` and `__gt__`). This is Python's *duck typing*: the class doesn't declare a data type; it only requires that the operations it uses work. Mixing values that can't be compared (for example `3` and `"three"`) raises a `TypeError` at the point of comparison.
- **No destructor needed.** The tree never has to free its nodes. When a `BST` object is no longer referenced, or when we set `self.root = None`, Python's garbage collector reclaims all the nodes that are no longer reachable. The [Recursive Methods](./recursive-methods.md) page shows the post-order traversal that is used to destroy a tree in languages without garbage collection, and a Python `clear()` method based on it.

:::info Added for the Python edition
This optional version uses type hints to document what the tree stores.
:::

If you want a type checker (such as `mypy` or your editor) to know what type of value a particular tree holds, you can make the class *generic* with a type variable. This changes nothing when the program runs; it only documents intent and lets tools catch mistakes such as inserting a `str` into a tree of `int`s. (Python 3.12+ also accepts the shorter `class BST[T]:` syntax.)

```python
from __future__ import annotations

from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class BST(Generic[T]):
    class Node(Generic[T]):
        def __init__(self, data: T, left: Optional[BST.Node[T]] = None,
                     right: Optional[BST.Node[T]] = None) -> None:
            self.data = data
            self.left = left
            self.right = right

    def __init__(self) -> None:
        self.root: Optional[BST.Node[T]] = None


numbers: BST[int] = BST()
words: BST[str] = BST()
```

The complete, tested BST, with every method from this chapter (iterative and recursive insert and search, all traversals, removal, height, depth, copy and clear), is in `code/J-Binary-Search-Trees/bst.py`.
