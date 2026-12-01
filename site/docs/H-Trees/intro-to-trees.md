---
id: intro-to-trees
title: "Trees"
sidebar_position: 40
description: "An introduction to Trees"
---

# Trees

A tree is a very important data structure. It has the ability to classify data and separate it reducing the overhead of search. It is used in many areas of computing. This section will introduce you to the idea of trees and some basic algorithms surrounding them.

## Definitions

This section will include some basic terminology used when describing trees. To help you understand the terminology, use the following diagram:

![](./images/inline-583c364b77.png)

**Node**: the thing that store the data within the tree . (each circle in the above diagram is a node)

**Root Node**: the top most node from which all other nodes come from. A is the root node of the tree.

**Subtree**: Some portion of the entire tree, includes a node (the root of the subtree) and every node that goes downwards from there. A is the root of the entire tree. B is the root of the subtree containing B,D,E and F

**Empty trees**: A tree with no nodes

**Leaf Node**: A node with only empty subtrees (no children) Ex. D,E,F,I,J,and G are all leaf nodes

**Children**: the nodes that is directly 1 link down from a node is that node's child node. Ex. B is the child of A. I is the child of H

**Parent** the node that is directly 1 link up from a node. Ex. A is parent of B. H is the parent of I

**Sibling**: All nodes that have the same parent node are siblings Ex. E and F are siblings of D but H is not

**Ancestor**: All nodes that can be reached by moving only in an upward direction in the tree. Ex. C, A and H are all ancestors of I but G and B are not.

**Descendants** or **Successors** of a node are nodes that can be reached by only going down in the tree. Ex. Descendants of C are G,H,I and J

**Depth**: Distance from root node of tree. Root node is at depth 0. B and C are at depth 1. Nodes at depth 2 are D,E,F,G and H. Nodes at depth 3 are I and J

**Height**: Total number of nodes from root to furthest leaf. Our tree has a height of 4.

**Path**: Set of branches taken to connect an ancestor of a node to the node. Usually described by the set of nodes encountered along the path.

**Binary tree**: A binary tree is a tree where every node has 2 subtrees that are also binary trees. The subtrees may be empty. Each node has a left child and a right child. Our tree is NOT a binary tree because B has 3 children.

**The following are NOT trees**

![](./images/inline-249d0689d8.png)

## Tree Implementation

By its nature, trees are typically implemented using a Node/link data structure like that of a linked list. In a linked list, each node has data and it has a next (and sometimes also a previous) reference. In a tree each node has data and a number of node references that refer to the node's children.

However, a linked structure is not the only way to implement a tree. We will see this when in the next pages use an array/a list to represent a binary heap. In this case, the root will be stored at index 0 and for any node stored at index i, we will calculate the left subtree's root, the right subtree's root, and the parent node's indexes with formulas. However, if you do this for non-complete trees, you would end up with many unused spaces in the array/list.

## Python Implementation of a Tree

:::info Added for the Python edition
This section shows how the definitions above look in working Python code.
:::

In Python, a "pointer" to a child is simply a reference to another node object, and an empty tree (or empty subtree) is represented by `None`. A general tree, where a node can have any number of children (like node B in the diagram, which has 3), stores its children in a Python list:

```python
from __future__ import annotations

from collections import deque
from typing import Any


class TreeNode:
    """A node holding some data and a list of references to its children."""

    def __init__(self, data: Any) -> None:
        self.data = data
        self.children: list[TreeNode] = []

    def add_child(self, child: TreeNode) -> TreeNode:
        """Attach ``child`` below this node and return it (handy for chaining)."""
        self.children.append(child)
        return child

    def is_leaf(self) -> bool:
        """A leaf has only empty subtrees, i.e. no children."""
        return len(self.children) == 0

    def __repr__(self) -> str:
        return f"TreeNode({self.data!r})"
```

The following builds the tree from the diagram at the top of this page:

```python
def build_notes_tree() -> TreeNode:
    """Build the example tree from the Definitions section of the notes."""
    a = TreeNode("A")
    b = a.add_child(TreeNode("B"))
    c = a.add_child(TreeNode("C"))
    for name in "DEF":
        b.add_child(TreeNode(name))
    c.add_child(TreeNode("G"))
    h = c.add_child(TreeNode("H"))
    h.add_child(TreeNode("I"))
    h.add_child(TreeNode("J"))
    return a
```

A **binary tree** node has exactly two subtree references, `left` and `right`, either of which may be `None` (an empty subtree):

```python
class Node:
    """A binary tree node. ``None`` represents an empty subtree."""

    def __init__(self, data: Any, left: Node | None = None,
                 right: Node | None = None) -> None:
        self.data = data
        self.left = left
        self.right = right
```

## Tree Traversals

:::info Added for the Python edition
This section introduces the standard ways of visiting every node of a tree, with Python code.
:::

A *traversal* visits every node of the tree exactly once, so it runs in $O(n)$ time for a tree with $n$ nodes. Traversals are covered again in detail in the Binary Search Tree chapter; here is a first look.

**Depth-first** traversals follow a branch as far down as possible before backing up. They are naturally written recursively, and the base case is the empty tree:

- **preorder**: visit the node, then its subtrees from left to right
- **postorder**: visit the subtrees from left to right, then the node
- **inorder** (binary trees only): visit the left subtree, then the node, then the right subtree

**Breadth-first** (also called **level-order**) traversal visits all nodes at depth 0, then all nodes at depth 1, and so on. It uses a queue: Python's `collections.deque` is the right tool, because `popleft()` is $O(1)$ whereas `list.pop(0)` has to shift every remaining element and is $O(n)$.

For the general tree:

```python
def preorder(node: TreeNode | None) -> list[Any]:
    """Visit a node, then each of its subtrees from left to right."""
    if node is None:
        return []
    result = [node.data]
    for child in node.children:
        result.extend(preorder(child))
    return result


def postorder(node: TreeNode | None) -> list[Any]:
    """Visit each subtree from left to right, then the node itself."""
    if node is None:
        return []
    result: list[Any] = []
    for child in node.children:
        result.extend(postorder(child))
    result.append(node.data)
    return result


def level_order(root: TreeNode | None) -> list[Any]:
    """Breadth-first traversal: all nodes at depth 0, then depth 1, and so on."""
    if root is None:
        return []
    result: list[Any] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        node = queue.popleft()          # O(1), unlike list.pop(0) which is O(n)
        result.append(node.data)
        queue.extend(node.children)
    return result
```

For a binary tree, the three depth-first orders differ only in *when* the node itself is visited:

```python
def preorder(node: Node | None) -> list[Any]:
    """Node, then left subtree, then right subtree."""
    if node is None:                      # base case: empty tree
        return []
    return [node.data] + preorder(node.left) + preorder(node.right)


def inorder(node: Node | None) -> list[Any]:
    """Left subtree, then node, then right subtree."""
    if node is None:
        return []
    return inorder(node.left) + [node.data] + inorder(node.right)


def postorder(node: Node | None) -> list[Any]:
    """Left subtree, then right subtree, then node."""
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.data]


def level_order(root: Node | None) -> list[Any]:
    """Breadth-first traversal using collections.deque as the queue."""
    result: list[Any] = []
    queue: deque[Node] = deque()
    if root is not None:
        queue.append(root)                # prime the queue
    while queue:
        curr = queue.popleft()
        result.append(curr.data)
        if curr.left is not None:
            queue.append(curr.left)
        if curr.right is not None:
            queue.append(curr.right)
    return result
```

Using the tree from the diagram at the top of the page:

```python
root = build_notes_tree()
print(" ".join(preorder(root)))
print(" ".join(postorder(root)))
print(" ".join(level_order(root)))
```

Output:

```text
A B D E F C G H I J
D E F B G I J H C A
A B C D E F G H I J
```

For the binary tree `Node("A", Node("B", Node("D"), Node("E")), Node("C", None, Node("F")))`, which looks like this:

```text
        A
      /   \
     B     C
    / \     \
   D   E     F
```

the traversals are: preorder `A B D E C F`, inorder `D B E A C F`, postorder `D E B F C A`, level order `A B C D E F`.

## Computing Height and Depth

:::info Added for the Python edition
This section turns the Height and Depth definitions into Python functions.
:::

These notes define **height** as the number of *nodes* on the path from the root to the furthest leaf, so the example tree has height 4, a single node has height 1, and an empty tree has height 0. The recursive definition is: the height of an empty tree is 0, otherwise it is 1 more than the height of the tallest subtree.

```python
def height(node: TreeNode | None) -> int:
    """Number of nodes on the longest root-to-leaf path (empty tree -> 0)."""
    if node is None:
        return 0
    return 1 + max((height(child) for child in node.children), default=0)
```

For a binary tree the same idea becomes:

```python
def height(node: Node | None) -> int:
    """Number of nodes on the longest root-to-leaf path (empty tree -> 0)."""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))
```

**Depth** is measured from the other end: it is the number of links from the root down to a node (the root is at depth 0). One way to compute it is to find the path from the root to the node; the depth is one less than the number of nodes on that path. The same path also gives you the node's **ancestors**.

```python
def find_path(node: TreeNode | None, target: Any) -> list[Any] | None:
    """Return the path (list of node data) from ``node`` down to ``target``.

    Returns ``None`` if ``target`` is not in the tree.
    """
    if node is None:
        return None
    if node.data == target:
        return [node.data]
    for child in node.children:
        path = find_path(child, target)
        if path is not None:
            return [node.data] + path
    return None


def depth(root: TreeNode | None, target: Any) -> int:
    """Distance (number of links) from the root to ``target``; root has depth 0.

    Returns -1 if ``target`` is not in the tree.
    """
    path = find_path(root, target)
    return -1 if path is None else len(path) - 1
```

```python
root = build_notes_tree()
print(height(root))                         # 4
print(depth(root, "A"), depth(root, "C"), depth(root, "I"))   # 0 1 3
print(find_path(root, "J"))                 # ['A', 'C', 'H', 'J']
```

:::note
Many textbooks (and many interview questions) instead define height as the number of *edges* on the longest path, so a single node has height 0 and an empty tree has height -1. Both definitions are common; always check which one is being used. To convert, subtract 1 from the value computed above.
:::

:::tip
Recursive tree functions use one Python stack frame per level of the tree. Python's default recursion limit is about 1000 (see `sys.getrecursionlimit()`), so a very tall, unbalanced tree can raise `RecursionError`. For such trees use an iterative version (an explicit stack for depth-first, a `deque` for breadth-first), or raise the limit with `sys.setrecursionlimit()` if you are sure the tree is not too deep.
:::

The complete, tested code for this page is in `code/H-Trees/general_tree.py` and `code/H-Trees/binary_tree.py`.

## Practice Questions

:::info Added for the Python edition
These questions let you check your understanding of the definitions and traversals.
:::

1. Using the tree diagram at the top of this page, list the siblings of G, the descendants of B, and the path from A to J.
2. What is the maximum number of nodes in a binary tree of height $h$ (using this page's definition of height)? What is the minimum?
3. Write a function `count_leaves(node)` for the binary `Node` class that returns the number of leaf nodes.
4. Modify `level_order()` so that it returns a list of lists, one list per level (for the example tree: `[['A'], ['B', 'C'], ['D', 'E', 'F', 'G', 'H'], ['I', 'J']]`).
5. Write a non-recursive preorder traversal of the general tree using a Python list as a stack. Why do you need to push the children in reverse order?

:::tip Answers to questions 1 and 2

1. G's sibling is H. The descendants of B are D, E and F. The path from A to J is A, C, H, J.
2. At most $2^h - 1$ nodes (every level completely full). At least $h$ nodes (every node has only one child, so the tree is a "stick").

:::
