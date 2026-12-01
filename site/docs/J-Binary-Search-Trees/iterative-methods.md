---
id: iterative-methods
title: "Iterative Methods"
sidebar_position: 46
description: "How to write iterative functions for BST"
---

# Iterative Methods

This section looks at the functions that are implemented iteratively (or the iterative version of the functions)

## Insert - Iterative version

This function will insert data into the tree. There are two ways to implement this function, either iteratively or recursively. We will start by looking at the iterative solution. In this situation, we begin by taking care of the empty tree situation. If the tree is empty we simply create a node and make `root` refer to that only node. Otherwise, we need to go down our tree until we find the place where we must do the insertion and then create the node.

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
        if self.root is None:
            self.root = BST.Node(data)
        else:
            # curr points to the variable we are currently looking at
            curr = self.root
            inserted = False

            while not inserted:
                if data < curr.data:
                    if curr.left is not None:
                        curr = curr.left
                    else:
                        curr.left = BST.Node(data)
                        inserted = True
                else:
                    if curr.right is not None:
                        curr = curr.right
                    else:
                        curr.right = BST.Node(data)
                        inserted = True
```

## Search - Iterative version

The key operation that is supported by a binary search tree is search. For our purposes we will simply look at finding out whether or not a value is in the tree or not. The search operation should never look at the entire tree. The whole point of the binary search tree is to make this operation fast. We should search it so that we can eliminate a portion of the tree with every search operation.

To do this we start at the root and compare that node's data against what we want. If it matches, we have found it. If not, we go either left or right depending on how data relates to the current node. If at any point we have an empty tree (ie the reference we are using for iterating through the tree becomes `None`) we stop the search and return `None`. If we find a node that matches we stop and return that node.

Returning the node (instead of just `True`/`False`) gives the caller access to the data that was found, which is useful when the tree stores records that are compared by a key. Because `None` is falsy and a `Node` object is truthy, the result can still be used directly as a yes/no answer, e.g. `if tree.search(42):`. For an explicit boolean, use `tree.search(42) is not None`.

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

    def search(self, data):
        curr = self.root

        while curr is not None:
            if data < curr.data:
                curr = curr.left
            elif data > curr.data:
                curr = curr.right
            else:
                return curr

        return None
```

## Breadth First Print

Writing a breadth-first traversal involves using the queue data structure to order what nodes to deal with next. You want to deal with the nodes from top to bottom left to right, and thus you use the queue to order the nodes. Here is an example of how we will do this.

We begin by declaring a queue (initially empty)

![Initial Empty Queue](./images/breadthfirst1.png)

### Prime the Queue

We start prime the queue by putting the root into the queue. In this example, we always check to ensure `None` is never added to the queue. Alternatively we allow the addition of `None` and decide how to deal with it when we dequeue.

![Prime the queue](./images/breadthfirst2.png)

Dequeue front of node and process it by adding its non-`None` children into the queue, print the node

![remove front node (20) and add 20&#39;s left and right children to queue, print 20](./images/breadthfirst3.png)

Continue by dequeuing front node and processing it in same manner

![remove front node (10) and add 10&#39;s left and right children to queue, print 10](./images/breadthfirst4.png)

Repeat again as 25 only has a right child only it is added

![Repeat again as 25 only has a right child only it is added](./images/breadthfirst5.png)

Repeat once again with 5 which has no children thus nothing is added to queue

![Repeat once again with 5 which has no children thus nothing is added to queue](./images/breadthfirst6.png)

Repeat again with 15 (also no children)

![Repeat again with 15 (also no children)](./images/breadthfirst7.png)

Repeat with 35 and add its children

![](./images/breadthfirst8.png)

Continue by removing 30

![](./images/breadthfirst9.png)

And one more time with 40

![](./images/breadthfirst10.png)

At this point queue is empty and thus, we have completed our breadth-first print of the tree.

In code form, this is how we will write our code. Python's standard library already provides a queue: `collections.deque` supports `append()` (enqueue at the back) and `popleft()` (dequeue from the front), both in $O(1)$ time, and an empty deque is falsy, so `while the_nodes:` loops until the queue is empty. (The diagrams say the queue stores pointers to the nodes; in Python it stores references to the same `Node` objects, so no nodes are copied.)

```python
from collections import deque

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

    def breadth_first_print(self):
        the_nodes = deque()

        if self.root is not None:
            the_nodes.append(self.root)

        while the_nodes:
            curr = the_nodes.popleft()

            if curr.left is not None:
                the_nodes.append(curr.left)
            if curr.right is not None:
                the_nodes.append(curr.right)

            print(curr.data, end=" ")
        print()
```

For the tree in the diagrams above (built by inserting 20, 10, 25, 5, 15, 35, 30, 40), this prints:

```text
20 10 25 5 15 35 30 40
```

:::note
The original version of these notes used `queue.Queue` from the `queue` module. That works too, but `queue.Queue` is designed for passing items between threads: every `put()` and `get()` acquires a lock, which makes it noticeably slower, and `get()` on an empty queue waits forever instead of raising an error. For an ordinary single-threaded algorithm, `collections.deque` is the right choice. Avoid using a plain `list` as a queue: `list.pop(0)` shifts every remaining element, so it is $O(n)$.
:::

## Remove - Iterative version

:::info Added for the Python edition
This section implements the removal algorithm described on the Binary Search Trees page.
:::

The [Binary Search Trees](./intro-to-bst.md) page describes how to remove a value; here it is in code. We first walk down the tree to find the node (`curr`), remembering its parent, because it is the parent's reference that must change. Then there are the three cases from that page:

1. **Leaf** (no children): the parent's reference becomes `None`.
2. **One child**: the parent's reference now refers to that child.
3. **Two children**: find the *inorder successor* (go right once, then as far left as possible). The successor's parent adopts the successor's right child, and the successor is promoted into the removed node's place, taking over both of its subtrees. If the successor is the removed node's own right child, it simply keeps its right subtree.

Cases 1 and 2 can share code: the replacement is whichever child is not `None` (or `None` if both are). Removing the root is handled by changing `self.root` instead of a parent's reference.

The methods in the rest of this page go inside the `BST` class shown above. Some have type hints; for those, put `from __future__ import annotations` and `from typing import Any, Iterator` at the top of the file.

```python
    def remove(self, data) -> bool:
        """Remove one node holding ``data``. Returns False if it isn't there."""
        parent = None
        curr = self.root
        # find the node to remove, remembering its parent
        while curr is not None and curr.data != data:
            parent = curr
            curr = curr.left if data < curr.data else curr.right
        if curr is None:
            return False

        if curr.left is not None and curr.right is not None:
            # case 3: two children. Find the inorder successor: go right once,
            # then as far left as possible. It never has a left child.
            succ_parent = curr
            succ = curr.right
            while succ.left is not None:
                succ_parent = succ
                succ = succ.left
            if succ_parent is not curr:
                # successor's parent adopts the successor's right child
                succ_parent.left = succ.right
                succ.right = curr.right
            succ.left = curr.left
            replacement = succ          # promote the successor into curr's place
        else:
            # case 1 (leaf): replacement is None
            # case 2 (one child): replacement is that child
            replacement = curr.left if curr.left is not None else curr.right

        if parent is None:
            self.root = replacement
        elif parent.left is curr:
            parent.left = replacement
        else:
            parent.right = replacement
        # nothing references curr any more, so Python's garbage collector frees it
        return True
```

Note the use of `is` in `parent.left is curr`: we want to know whether the parent's left reference refers to *this very node object*, not whether two nodes hold equal data.

Using the tree and the removals from the Binary Search Trees page:

```python
t = BST()
for v in [4, 2, 8, 1, 3, 6, 14, 5, 7, 13, 15, 9, 16, 11, 10, 12]:
    t.insert(v)
t.remove(7)     # leaf
t.remove(6)     # only a left child
t.remove(8)     # two children: replaced by its inorder successor, 9
print(t.preorder())
print(t.remove(100))
```

Output:

```text
[4, 2, 1, 3, 9, 5, 14, 13, 11, 10, 12, 15, 16]
False
```

## Inorder Traversal - Iterative version

:::info Added for the Python edition
This section shows how to do a depth-first traversal without recursion.
:::

The next page writes the depth-first traversals recursively, which is the most natural way. They can also be written iteratively by managing a stack ourselves: a Python `list` used with `append()` and `pop()` is an efficient stack. For an inorder traversal, we go as far left as possible, pushing every node we pass; when we can't go further left, we pop a node, visit it, and then repeat the process on its right subtree.

```python
    def inorder_iterative(self) -> list[Any]:
        """Inorder traversal with an explicit stack instead of recursion."""
        result = []
        stack = []
        curr = self.root
        while stack or curr is not None:
            while curr is not None:      # go as far left as possible
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            result.append(curr.data)
            curr = curr.right
        return result
```

Iterative versions matter in Python because every recursive call uses a stack frame, and Python stops a program with `RecursionError` once about 1000 calls are nested (see `sys.getrecursionlimit()`). A BST built from already-sorted data is a "stick" whose height equals the number of nodes, so recursive methods fail on such a tree with more than about 1000 values, while the iterative `insert()`, `search()`, `breadth_first_print()`, `remove()` and `inorder_iterative()` work for any height:

```python
stick = BST()
for v in range(5000):            # sorted input: every node only has a right child
    stick.insert(v)              # fine: iterative
stick.recursive_insert(5000)     # RecursionError: maximum recursion depth exceeded
```

`sys.setrecursionlimit()` can raise the limit, but setting it very high risks crashing the interpreter, so it is better to keep trees balanced (see the AVL and red-black tree pages) or use iterative code.

The complete, tested code for every method in this chapter is in `code/J-Binary-Search-Trees/bst.py`.
