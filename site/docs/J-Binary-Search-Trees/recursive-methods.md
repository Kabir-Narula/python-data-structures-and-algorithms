---
id: recursive-methods
title: "Recursive Methods"
sidebar_position: 47
description: "How to write recursive functions for BST"
---

# Recursive Methods

One of the way to look at a binary search tree is to define the tree recursively. A binary search tree is either empty or consists of a root node who has two children each of which is a binary search tree. This recursive nature makes certain functions easy to write recursively. This portion of the implementation will look at how to write member functions recursively.

For all recursive functions involving a binary search tree, you typically need at least one argument that gives you access to the root of a subtree. The public interfaces for these recursive functions will typically start it off by passing in the root as the first argument.

When writing these functions, we look at the problem in terms of the subtree. Often the base case will involve dealing with an empty subtree (or doing nothing with an empty subtree). This section of the notes will deal with some details about how this can be accomplished and some typical ways of dealing with recursive solutions.

:::note
The notes call the recursive helper methods "private": they are meant to be called only by the public method of the same purpose. Python has no `private` keyword; by convention a name starting with an underscore (e.g. `_r_search`) signals "internal, don't call from outside the class". The code on this page keeps the plain names (`r_search`, `ins`, `print_inorder`, ...) so it is easy to match with the explanations.
:::

## search - recursive function

This is the same function as the iterative version of the search (does the same thing). Only difference is that it is written recursively.

As stated earlier, recursive functions for our trees typically involve looking at it in terms of what to do with a tree (defined as root of the tree).

For the recursive search() function, we will need to write a recursive function and call it from the public search() function. The recursive function will not only have data for the argument but also the root of the subtree where we will be trying to find the data. Note that we cannot use the data member root because we will lose the tree if we do. We must actually pass in the argument so that it can change in each call without causing the root to be modified. Thus, our recursive function has the following prototype:

```python
def r_search(self, data, subtree)
```

The above function returns the node containing data if data is in the tree whose root is referred to by subtree, `None` otherwise. (As with the iterative version, the returned node is truthy and `None` is falsy, so the result can be used as a yes/no answer.)

As with all recursive cases we always want to start by figuring out the base case of the recursive function

Under what circumstances would it be so easy to find the answer we can confidently return the result immediately? So, given a tree (where all we see is the reference to the root node) what situations would allow us to know that we have a result.

In our case there are two base cases:

- the tree is empty. If the tree is empty, the value can't be in the tree, so we can return `None` immediately.
- the tree is not empty but the value we want is in the root of the tree. If that is the case we don't need to look at the rest of the tree. We already know that its there.

:::caution

a tree being empty is usually a base case for recursive functions involving a binary search tree. If this is not a base case you are considering, you should ask why and what would happen if you got an empty tree and whether or not you have made a mistake.

:::

So... what if its not a base case? Well if its not a base case, then we know the following:

- there is a tree with at least a root node
- the data isn't in the root node

Thus if the value exists, its either in the left subtree or the right subtree of the root. As the BST places data so that values in right subtree is bigger than value in current node and value in left is smaller, which subtree we look at depends on how the data compares against the root. If the data is smaller than value in root, then it could only be in left subtree if it there at all. Similarly if it is bigger, it could only be in right subtree. Therefore to find if value is in tree we simply make the recursive call to search() using either subtree's left or subtree's right.

:::info

For any function that involves looking for a value in the tree it is never more correct to look at both left and right. The difference will be O(log n) vs O(n)

:::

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

    def r_search(self, data, subtree):
        if subtree is None:
            return None
        else:
            if data < subtree.data:
                return self.r_search(data, subtree.left)
            elif data > subtree.data:
                return self.r_search(data, subtree.right)
            else:
                return subtree

    def search_recursive(self, data):
        return self.r_search(data, self.root)
```

## Insert - recursive version

Similar to search, we must write a separate private recursive insert() function that is called from the public insert function. Similar to search(), the recursive insert function also requires a reference to the root of the subtree we are trying to insert the data into. We think about this as inserting data into subtree. In python, there isn't really a pass by reference concept. As such, we will need to utilize the return statement in order to correctly attach our new tree.

```python
def ins(self, data, subtree):
```

Why can't we simply assign the new node to `subtree`? When a function is called, Python binds the parameter name to the same object the caller passed in (this is sometimes called "pass by assignment" or "pass by object reference"). Assigning a new value to the parameter (`subtree = BST.Node(data)`) only re-binds the *local* name `subtree`; the caller's variable (for example `self.root`, or the parent's `left` attribute) still refers to whatever it referred to before, in this case `None`. Languages like C++ can pass a *reference to the pointer* so that the function changes the caller's variable directly, but Python has no equivalent. Instead, `ins()` **returns** the root of the subtree after the insertion, and the caller stores that result back into its own reference:

- if the subtree was empty, the returned root is the brand new node, and the caller's `None` is replaced by it
- otherwise the returned root is the same node that was passed in, so the assignment just stores the same reference again (harmless)

This "return the new root of the subtree and let the caller re-attach it" pattern appears in almost every recursive Python function that changes the shape of a tree, including removal later on this page.

As with search, we want to start by figuring the base and recursive cases. For the base case, if the tree was empty we will simply make the current node the root of the tree. If not, we will want to insert the value either into the left or right subtree depending on how it compares to the data in the root of the subtree.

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

    def ins(self, data, subtree):
        if subtree is None:
            return BST.Node(data)
        elif data < subtree.data:
            subtree.left = self.ins(data, subtree.left)
            return subtree
        else:
            subtree.right = self.ins(data, subtree.right)
            return subtree

    def recursive_insert(self, data):
        self.root = self.ins(data, self.root)
```

:::info

There are other solutions where you would check if left/right child is `None` and then simply make the new node if it is instead of doing the recursive call. Doing it that way requires an extra check to ensure root itself isn't `None` in the original insert function. Its takes a bit more work to ensure the code works for all cases.

:::

## InOrder Print function

To print all values in the tree from smallest to biggest, we can write the function recursively. This is an example of an inorder tree traversal. That is we will visit every node in the tree exactly one time and process it exactly one time.

This function is most easily written recursively. As with all other recursive function for bst we will pass in the root of the subtree. This function (`print_inorder()`) will be called from the public `inorder_print()` function.

The base case for this function is simply that of an empty tree. If the tree is empty, there is nothing to print so we do nothing and exit function.

if tree isn't empty we want to start by printing all values smaller than the current node (stored in left subtree), then the current node then all the values bigger than the current node (stored in right subtree). if its a tree, we'll use the `print_inorder()` function to print those so that they will be printed in order also.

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

    def print_inorder(self, subtree):
        if subtree is not None:
            self.print_inorder(subtree.left)
            print(subtree.data, end=" ")
            self.print_inorder(subtree.right)

    def inorder_print(self):
        self.print_inorder(self.root)
        print("")
```

:::info

In this solution notice we don't check the references before we make the function calls for recursive functions... the first thing we do when we enter the function is ensure the reference isn't `None` so there is no need to do a check before hand. This method has the advantage that it doesn't create a special case for empty trees (ie `self.root is None`). `self.root` is handled the same as any other other Node reference.

:::

## Pre Order Print

The pre-order print function is similar to the inorder print function except that we print the current node before printing its subtrees. This is the ordering that would be used if we were to do something like listing the contents of a file system.

The code for this is pretty much identical to `print_inorder()`. The only difference is in when we print the current node. What we want to do is print the current node, then its left and right subtrees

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

    def print_preorder(self, subtree):
        if subtree is not None:
            print(subtree.data, end=" ")
            self.print_preorder(subtree.left)
            self.print_preorder(subtree.right)

    def pre_order_print(self):
        self.print_preorder(self.root)
        print("")
```

:::note
In the original notes, both public print methods on this page were called `print()`. A Python class can only have one method with a given name (the second `def` silently replaces the first), so they are named `inorder_print()` and `pre_order_print()` here, matching the declaration on the BST Implementation page.
:::

## Destructor

A destructor must deallocate every node in the tree. There are different ways that this could be done but the simplest is to write a post-order tree traversal. The reason its a traversal is simply because we need to visit every node in the tree and destroy it. The reason it has to be done in a post order manner is because we must first destroy both subtrees attached to a node before deleting the node or we will lose access to those subtrees.

**In Python we do not write a destructor for the tree.** Python manages memory automatically. In CPython (the standard Python interpreter) every object keeps track of how many references refer to it, and when that count drops to zero the object is freed immediately; a separate garbage collector also cleans up groups of objects that only refer to each other. The nodes of our tree are referred to only by `self.root` and by the `left`/`right` attributes of their parent. So as soon as the tree itself is no longer used, or we set `self.root = None`, the root node is freed, which removes the only references to its children, which are then freed, and so on all the way down. Python does have a `__del__` method that runs when an object is about to be freed, but it is rarely needed and is not used for this.

What a tree class in Python *does* commonly offer is a `clear()` method that empties the tree (like `list.clear()` and `dict.clear()`). Setting `self.root = None` is all it really needs. The version below also shows the post-order traversal the notes describe, written as a private recursive function called `destroy`. Instead of deallocating a node, it unlinks the node's children, again strictly after both subtrees have been processed:

```python
    def destroy(self, subtree):
        if subtree is not None:
            self.destroy(subtree.left)
            self.destroy(subtree.right)
            # unlink the children; once nothing refers to a node, it is freed
            subtree.left = None
            subtree.right = None

    def clear(self):
        self.destroy(self.root)
        self.root = None
```

As with all the other traversals, we have a base case where if the tree is empty we do nothing. Otherwise we will simply first begin by destroying the left subtree, then the right subtree, and only then process the root node of the current subtree (referred to by the argument subtree). In Python, `destroy()` is optional (`clear()` would work with just `self.root = None`), but the same post-order pattern is required whenever processing a node depends on its subtrees already being processed, as in the height function below, or when each node holds a resource, such as an open file, that must be closed explicitly.

## Post Order Print and Traversals that Return Lists

:::info Added for the Python edition
This section completes the set of depth-first traversals and shows a more reusable way to write them.
:::

Post-order is the third depth-first ordering: both subtrees first, then the node. (Like `destroy()` and `clear()` above, the methods from here on go inside the `BST` class. Some have type hints; for those, put `from __future__ import annotations` and `from typing import Any, Iterator` at the top of the file.)

```python
    def print_postorder(self, subtree):
        if subtree is not None:
            self.print_postorder(subtree.left)
            self.print_postorder(subtree.right)
            print(subtree.data, end=" ")

    def post_order_print(self):
        self.print_postorder(self.root)
        print("")
```

Printing is handy for learning, but a function that *returns* the values is more useful: the caller can print them, test them, or use them for something else. One recursive helper can produce all three orders. It appends to a list that is passed down through the calls (lists are mutable, so every call appends to the same list object):

```python
    def _collect(self, subtree, order: str, out: list[Any]) -> None:
        """Append the values of ``subtree`` to ``out`` in pre/in/post order."""
        if subtree is not None:
            if order == "pre":
                out.append(subtree.data)
            self._collect(subtree.left, order, out)
            if order == "in":
                out.append(subtree.data)
            self._collect(subtree.right, order, out)
            if order == "post":
                out.append(subtree.data)

    def preorder(self) -> list[Any]:
        out: list[Any] = []
        self._collect(self.root, "pre", out)
        return out

    def inorder(self) -> list[Any]:
        out: list[Any] = []
        self._collect(self.root, "in", out)
        return out

    def postorder(self) -> list[Any]:
        out: list[Any] = []
        self._collect(self.root, "post", out)
        return out
```

For the example tree on the Binary Search Trees page, `postorder()` returns `[1, 3, 2, 5, 7, 6, 10, 12, 11, 9, 13, 16, 15, 14, 8, 4]`.

## Remove - recursive version

:::info Added for the Python edition
This section implements the three removal cases from the Binary Search Trees page recursively.
:::

Removal uses the same "return the new root of the subtree" pattern as `ins()`. `r_remove(data, subtree)` removes `data` from `subtree` and returns whatever should now be the root of that subtree; the caller stores it back into `subtree.left`, `subtree.right` or `self.root`.

- **Empty subtree**: the value isn't there; return `None` (the subtree stays empty).
- **Value is smaller/bigger than the root**: remove it from the left/right subtree and re-attach the result.
- **Value is in the root**:
  - **no left child** (this covers leaves): the right subtree (possibly `None`) takes the root's place
  - **no right child**: the left subtree takes its place
  - **two children**: find the inorder successor `succ` (go right once, then as far left as possible), unlink it from the right subtree with `r_remove_min()`, then give it the removed node's two subtrees and return it so that it takes the removed node's place

```python
    def r_remove(self, data, subtree):
        """Remove ``data`` from ``subtree``; return the (possibly new) subtree root."""
        if subtree is None:
            return None                                  # not found: nothing changes
        if data < subtree.data:
            subtree.left = self.r_remove(data, subtree.left)
        elif data > subtree.data:
            subtree.right = self.r_remove(data, subtree.right)
        else:
            if subtree.left is None:                     # leaf, or right child only
                return subtree.right
            if subtree.right is None:                    # left child only
                return subtree.left
            # two children: detach the inorder successor and promote it
            succ = subtree.right
            while succ.left is not None:
                succ = succ.left
            succ.right = self.r_remove_min(subtree.right)
            succ.left = subtree.left
            return succ
        return subtree

    def r_remove_min(self, subtree):
        """Unlink the smallest node of a non-empty ``subtree``; return new root."""
        if subtree.left is None:
            return subtree.right
        subtree.left = self.r_remove_min(subtree.left)
        return subtree

    def remove_recursive(self, data) -> bool:
        found = self.search(data) is not None
        self.root = self.r_remove(data, self.root)
        return found
```

`r_remove_min()` is itself a small recursive removal: the smallest node of a subtree is the one with no left child, and it is replaced by its right subtree, which is exactly the "parent of the inorder successor must link to the right child of the inorder successor" step from the Binary Search Trees page.

:::tip
Many textbooks write the two-children case by *copying* the successor's data into the node being removed and then removing the successor from the right subtree (`subtree.data = succ.data`). That is shorter, but it is a different node object that disappears from the tree, which matters if other code holds references to nodes (for example, a node returned by `search()`). The version above moves the successor node itself, as the diagrams in these notes do.
:::

## Height, Depth, Copy and Counting

:::info Added for the Python edition
This section adds other common BST methods that are naturally recursive.
:::

**Height.** Using the definition from the Trees page (the number of nodes on the longest path from the root to a leaf), the height of an empty tree is 0, otherwise it is 1 more than the taller of the two subtrees. This is a post-order computation: both subtrees must be measured before the node can be.

```python
    def r_height(self, subtree):
        if subtree is None:
            return 0
        return 1 + max(self.r_height(subtree.left), self.r_height(subtree.right))

    def height(self):
        return self.r_height(self.root)
```

**Depth** of a value (the number of links from the root to its node) only needs to follow the search path, so a loop is simplest:

```python
    def depth(self, data):
        """Number of links from the root to the node holding ``data`` (-1 if absent)."""
        curr = self.root
        d = 0
        while curr is not None:
            if data < curr.data:
                curr = curr.left
            elif data > curr.data:
                curr = curr.right
            else:
                return d
            d += 1
        return -1
```

**Copy.** Assigning a tree to another variable (`t2 = t`) does not copy anything: both names refer to the same `BST` object. A *deep copy*, with its own separate nodes, is built in pre-order: create the copy of the root, then the copies of its subtrees. (`copy.deepcopy(t)` from the standard library also works, but it is recursive too and is slower.)

```python
    def r_copy(self, subtree):
        if subtree is None:
            return None
        return BST.Node(subtree.data,
                        self.r_copy(subtree.left),
                        self.r_copy(subtree.right))

    def copy(self):
        new_tree = BST()
        new_tree.root = self.r_copy(self.root)
        return new_tree
```

**Counting nodes**, and making the tree work with Python's built-in `len()`, the `in` operator, and `for` loops by defining the special methods `__len__`, `__contains__` and `__iter__`:

```python
    def r_count(self, subtree):
        if subtree is None:
            return 0
        return 1 + self.r_count(subtree.left) + self.r_count(subtree.right)

    # ------------------------------------------------------------------
    # Pythonic conveniences
    # ------------------------------------------------------------------
    def __len__(self) -> int:
        return self.r_count(self.root)

    def __contains__(self, data) -> bool:
        return self.search(data) is not None

    def __iter__(self) -> Iterator[Any]:
        """Iterate over the values in sorted (inorder) order."""
        return iter(self.inorder_iterative())
```

(`inorder_iterative()` is shown on the Iterative Methods page.) Putting it all together with the example tree from the Binary Search Trees page:

```python
t = BST()
for v in [4, 2, 8, 1, 3, 6, 14, 5, 7, 13, 15, 9, 16, 11, 10, 12]:
    t.recursive_insert(v)

print(t.search_recursive(11).data, t.search_recursive(99))
print(t.height(), t.depth(10), len(t), 7 in t)
print(list(t))

c = t.copy()
c.remove_recursive(8)
print(c.preorder())
print(t.preorder())     # the original is unchanged
c.clear()
print(len(c), len(t))
```

Output:

```text
11 None
7 6 16 True
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
[4, 2, 1, 3, 9, 6, 5, 7, 14, 13, 11, 10, 12, 15, 16]
[4, 2, 1, 3, 8, 6, 5, 7, 14, 13, 9, 11, 10, 12, 15, 16]
0 16
```

:::caution
Every recursive call adds a frame to Python's call stack, and Python raises `RecursionError` once roughly 1000 calls are nested (`sys.getrecursionlimit()`). Recursive BST methods are only as deep as the tree is tall, so they are fine for balanced trees, but a tree built from sorted data with thousands of values is too tall for them. See the end of the Iterative Methods page.
:::

The complete, tested code for every method in this chapter is in `code/J-Binary-Search-Trees/bst.py`.

## Practice Questions

:::info Added for the Python edition
These questions let you practise writing recursive tree methods.
:::

1. Write a recursive `r_min(subtree)` that returns the smallest value in a non-empty subtree. Why do you only need to look left?
2. Write a recursive `count_leaves()` method.
3. Write `range_values(low, high)` that returns, in sorted order, all values $v$ with $low \le v \le high$. Make sure it skips subtrees that can't contain such values.
4. Write `is_bst(subtree, low, high)` that checks whether a binary tree satisfies the BST ordering rule. Why is it not enough to compare each node only with its two children?
5. What would go wrong in `ins()` if the line `subtree.left = self.ins(data, subtree.left)` were written as just `self.ins(data, subtree.left)`?
6. Write a generator method `__iter__` that yields the values in order using `yield from` and recursion, instead of building a list first.
