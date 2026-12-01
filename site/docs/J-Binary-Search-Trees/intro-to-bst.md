---
id: intro-to-bst
title: "Binary Search Trees"
sidebar_position: 44
description: "An introduction to Binary Search Trees"
---

# Binary Search Trees

Binary search trees (BST) are binary trees where values are placed in a way that supports efficient searching. In a BST, all values in the left subtree \< value in current node \< all values in the right subtree. This rule must hold for EVERY subtree, ie every subtree must be a binary search tree if the whole tree is to be a binary search tree. The following is a binary search tree:

![](./images/bst1.png)

The following is NOT a binary search tree as the values are not correctly ordered:

![](./images/bst2.png)

A binary search tree allows us to quickly perform a search on a linking structure (under certain conditions which we will explore later). To find a value, we simply start at the root and look at the value. If our key is less than the value, search left subtree. If key is greater than value search right subtree. It provides a way for us to do a "binary search" on a linked structure which is not possible with a linear linked list. During the search, we will never have to search the subtrees we eliminate in the search process... thus at worst, searching for a value in a binary search tree is equivalent to going through all the nodes from the root to the furthest leaf in the tree.

## Insertion

To insert into a binary search tree, we must maintain the nodes in sorted order. There is only one place an item can go. Example Insert the numbers 4,2,3,5,1, and 6 in to an initially empty binary search tree in the order listed. Insertions always occur by inserting into the first available empty subtree along the search path for the value:

Insert 4:

![](./images/inline-d7968b6d69.png)

Insert 2: 2 is \< 4 so it goes left

![](./images/inline-46e0768114.png)

Insert 3: 3 is less than 4 but more than 2 so it goes to left of 4, but right of 2

![](./images/inline-5398b2ab41.png)

Insert 5: 5 is \> 4 so it goes right of 4

![](./images/bst6.png)

Insert 1: 1 is \< 4 so it goes to left of 4. 1 is also \< 2 so it goes to left of 2

![](./images/bst7.png)

Insert 6: 6 is \> 4 so it goes to right of 4. 6 is also \> 5 so it goes to right of 5

![](./images/bst8.png)

## Removal

In order to delete a node, we must be sure to link up the subtree(s) of the node properly. Let us consider the following situations.

Suppose we start with the following binary search tree:

![](./images/bst9.png)

Suppose we were to remove 7 from the tree. Removing this node is relatively simple, we simply have to ensure that the reference to it from node 6 is set to `None`. Once nothing refers to the node any more, Python's garbage collector reclaims its memory automatically (there is no explicit `delete` in Python):

![](./images/bst10.png)

Now, Lets remove the node 6 which has only a left child but no right child. This is also easy. all we need to do is make the reference from the parent node refer to the left child.

![](./images/bst11.png)

Thus our tree is now:

![](./images/bst12.png)

Now suppose we wanted to remove a node like 8. We cannot simply make 4 point to 8's child as there are 2 children. While it is possible to do something like make parent point to right child then attach left child to the left most subtree of the right child, doing so would cause the tree to be bigger and is not a good solution.

Instead, we should find the inorder successor (next biggest descendent) to 8 and promote it so that it replaces 8.

The inorder successor can be found by going to the right child of 8 then going as far left as possible. In this case, 9 is the inorder successor to 8:

![](./images/bst13.png)

The inorder successor will either be a leaf node or it will have a right child only. It will never have a left child because we found it by going as far left as possible.

Once found, we can promote the inorder successor to take over the place of the node we are removing. The parent of inorder successor must link to the right child of the inorder successor.

![](./images/bst14.gif)

In the end we have:

![](./images/bst15.png)

## Traversals

There are a number of functions that can be written for a tree that involves iterating through all nodes of the tree exactly once. As it goes through each node exactly 1 time, the runtime should not exceed O(n)

These include functions such as print, copy, even the code for destroying the structure is a type of traversal.

Traversals can be done either depth first (follow a branch as far as it will go before backtracking to take another) or breadth-first, go through all nodes at one level before going to the next.

### Depth First Traversals

There are generally three ordering methods for depth first traversals. They are:

- preorder
- inorder
- postorder

In each of the following section, we will use this tree to describe the order that the nodes are "visited". A visit to the node, processes that node in some way. It could be as simple as printing the value of the node:

![](./images/bst9.png)

#### Preorder traversals

- visit a node
- visit its left subtree
- visit its right subtree

4, 2, 1, 3, 8, 6, 5, 7, 14, 13, 9, 11, 10, 12, 15, 16

#### Inorder traversals:

- visit its left subtree
- visit a node
- visit its right subtree

1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16

Notice that this type of traversal results in values being listed in its sorted order

#### Postorder traversals:

- visit its left subtree
- visit its right subtree
- visit a node

1, 3, 2, 5, 7, 6, 10, 12, 11, 9, 13, 16, 15, 14, 8, 4

This is the type of traversal you would use to destroy a tree.

:::note
In Python you never have to destroy a tree yourself: once nothing refers to the root any more (for example after `tree.root = None`), the garbage collector reclaims every node. A post-order traversal is still the right order whenever a node must be processed only after both of its subtrees, for example to compute the height of a tree or the total size of a folder on disk. See the [Recursive Methods](./recursive-methods.md) page for more.
:::

### Breadth-First Traversal

A breadth-first traversal involves going through all nodes starting at the root, then all its children then all of its children's children, etc. In otherwords we go level by level.

Given the following tree:

![](./images/bst9.png)

A breadth-first traversal would result in:

4, 2, 8, 1, 3, 6, 14, 5, 7, 13, 15, 9, 16, 11, 10, 12

## Trying It in Python

:::info Added for the Python edition
This section shows how to reproduce every example on this page with the BST class built in the next three pages.
:::

The next pages build a `BST` class step by step (the complete, tested version is in `code/J-Binary-Search-Trees/bst.py`). Inserting the values of the example tree in breadth-first order rebuilds exactly the tree pictured above, and the traversal methods reproduce the orderings listed on this page:

```python
t = BST()
for v in [4, 2, 8, 1, 3, 6, 14, 5, 7, 13, 15, 9, 16, 11, 10, 12]:
    t.insert(v)

print(t.preorder())
print(t.inorder())
print(t.postorder())
print(t.breadth_first())
```

Output:

```text
[4, 2, 1, 3, 8, 6, 5, 7, 14, 13, 9, 11, 10, 12, 15, 16]
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
[1, 3, 2, 5, 7, 6, 10, 12, 11, 9, 13, 16, 15, 14, 8, 4]
[4, 2, 8, 1, 3, 6, 14, 5, 7, 13, 15, 9, 16, 11, 10, 12]
```

The removal example works the same way: `t.remove(7)` (a leaf), then `t.remove(6)` (one child), then `t.remove(8)` (two children, replaced by its inorder successor 9) leaves a tree whose preorder traversal is `[4, 2, 1, 3, 9, 5, 14, 13, 11, 10, 12, 15, 16]`, which is the final tree pictured in the Removal section.

## Runtime Summary

:::info Added for the Python edition
This section summarizes how the shape of the tree affects the speed of each operation.
:::

Search, insert and remove all walk a single path from the root downwards, so their cost is proportional to the **height** $h$ of the tree. How big $h$ is depends on the order in which values were inserted:

| Operation | Balanced tree ($h \approx \log_2 n$) | Degenerate tree ($h = n$) |
| --- | --- | --- |
| search | $O(\log n)$ | $O(n)$ |
| insert | $O(\log n)$ | $O(n)$ |
| remove | $O(\log n)$ | $O(n)$ |
| find minimum / maximum | $O(\log n)$ | $O(n)$ |
| any traversal (pre/in/post-order, breadth-first) | $O(n)$ | $O(n)$ |

A *degenerate* tree happens, for example, when values are inserted in already-sorted order: every new value goes to the right of the previous one, and the "tree" is really a linked list. This is the "certain conditions" mentioned at the start of this page; self-balancing trees such as AVL trees and red-black trees (covered later in these notes) fix it by keeping the height $O(\log n)$.

:::tip Binary search trees and Python's built-in types
Python has no built-in BST type. In practice:

- For "is this value present?" and key/value lookups, use `set` and `dict`. They are hash tables with $O(1)$ average lookups, but they do not keep keys in sorted order.
- For a sorted collection, keep a sorted `list` and use the `bisect` module to search it in $O(\log n)$. Insertion with `bisect.insort` is $O(n)$ because elements must shift, but that shifting is a fast memory move, so it works well for moderate sizes.
- The popular third-party package `sortedcontainers` (`SortedList`, `SortedDict`, `SortedSet`) gives fast sorted-order operations for large collections.

Writing your own BST is still the best way to understand how ordered data structures, and databases' tree-based indexes, work.
:::

## Practice Questions

:::info Added for the Python edition
These questions let you check your understanding of BST insertion, removal and traversals.
:::

1. Draw the BST created by inserting 50, 30, 70, 20, 40, 60, 80, 35, 45 in that order. List its preorder, inorder, postorder and breadth-first traversals.
2. In the tree from question 1, remove 30. Which node replaces it and why?
3. Insert 1, 2, 3, 4, 5 into an empty BST. What is its height? What order of insertion of the same values gives the smallest height?
4. Given only the preorder traversal of a BST, `8, 3, 1, 6, 4, 7, 10, 14, 13`, draw the tree. Why is this possible for a BST but not for an arbitrary binary tree?
5. The inorder predecessor (the biggest value in the left subtree) could be used instead of the inorder successor when removing a node with two children. How would you find it?

:::tip Answers to questions 1 and 2

1. Preorder: 50, 30, 20, 40, 35, 45, 70, 60, 80. Inorder: 20, 30, 35, 40, 45, 50, 60, 70, 80. Postorder: 20, 35, 45, 40, 30, 60, 80, 70, 50. Breadth-first: 50, 30, 70, 20, 40, 60, 80, 35, 45.
2. 30 has two children, so it is replaced by its inorder successor: go right once (to 40), then as far left as possible, which reaches 35. Since 35 has no right child, 40's left becomes empty.

:::
