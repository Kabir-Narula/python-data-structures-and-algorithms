---
id: balance
title: "Tree Balance"
sidebar_position: 49
description: "description of balance"
---

# Tree Balance

Before we consider how to make our tree behave properly, we should consider what it means for a tree to be "tree shaped". We want something a little more formal than just "tree shaped". In this section we look into these definitions:

## Perfectly Balanced Binary Trees

A binary tree is perfectly balanced if for every node within the tree, the number of nodes in its right and left subtrees differ by no more than one.

Note how this definition says that this is true for every node... not just the root.

So if we take any subtree within a perfectly balanced tree, that subtree will be perfectly balanced.

Here are a few trees that are perfectly balanced.

![perfectly balanced trees](./images/pbalanced.jpg)

Here are a few that are not perfectly balanced and why they are not. ![not perfectly balanced trees](./images/notpbalanced.jpg)

Notice that with this definition, a complete binary tree (which we said was a good tree) may not be perfectly balanced.

What this tells you is that the perfectly balanced tree description is too restrictive and will exclude many trees that actually have same performance as that of a perfectly balanced tree. Getting a tree to be perfectly balanced is also an expensive process. Thus, we typically will allow for a more relaxed definition of what a good "tree shape" is

## Height Balanced Binary Trees

A binary tree is height balanced if for every node within the tree, the height of its right and left subtrees differ by no more than one.

Notice how this definition is almost the same as that of perfectly balanced trees. The only difference is that we measure the height of the tree as opposed to the number of nodes in the tree. This is useful as the height measures the maximum number of nodes we will consider.

Similar to perfectly balanced trees, the height balanced definition is recursively applied. Thus every subtree of a height balanced tree is also height balanced.

Here are some height balanced binary trees

![height balanced trees](./images/heightbalanced.jpg)

Here are some non-height balanced binary trees ![not height balanced trees](./images/notheightbalanced.jpg)

By ensuring that the trees on either side of a node are never significantly taller than each other, we can ensure that any operation done will never visit more nodes regardless of the value of the operand. This is how AVL trees work. By storing the height of a node's subtree in each node, a node balance can easily be calculated and used to maintain height balance

## Branches

A branch is defined as all the nodes from the root of the tree to a leaf inclusive of both root and leaf. Another way of looking at whether a tree is "tree shaped" is to consider the differences between the length of the branches. We can look at whether or not a tree is good by looking at the differences in the length of the branches. This is how red-black trees work. They use a set of node colouring rules to ensure that no branch is more than twice the length of any other branch in the tree.

## Checking the definitions in Python

:::info Added for the Python edition
Small Python functions that test whether a tree meets each definition.
:::

To keep the examples short, a tree is written here as nested tuples `(data, left, right)`, with `None` for an empty tree. Both checks follow the definitions directly: compute something for the left and right subtree of every node and compare. To avoid visiting the same nodes over and over, each helper returns `-1` as soon as it finds a subtree that fails, so every node is visited once and each check is $O(n)$.

```python
def is_perfectly_balanced(tree: Tree) -> bool:
    def count(t: Tree) -> int:
        """Node count of t, or -1 if some subtree is not perfectly balanced."""
        if t is None:
            return 0
        left, right = count(t[1]), count(t[2])
        if left < 0 or right < 0 or abs(left - right) > 1:
            return -1
        return left + right + 1
    return count(tree) >= 0


def is_height_balanced(tree: Tree) -> bool:
    def height(t: Tree) -> int:
        """Height of t (empty = 0, leaf = 1), or -1 if not height balanced."""
        if t is None:
            return 0
        left, right = height(t[1]), height(t[2])
        if left < 0 or right < 0 or abs(left - right) > 1:
            return -1
        return max(left, right) + 1
    return height(tree) >= 0


def branch_lengths(tree: Tree) -> list[int]:
    """Length (in nodes) of every root-to-leaf branch, left to right."""
    if tree is None:
        return []
    _, left, right = tree
    if left is None and right is None:
        return [1]
    return [n + 1 for n in branch_lengths(left) + branch_lengths(right)]
```

Here is a complete binary tree that is height balanced but **not** perfectly balanced, as the note above warned. The root's left subtree has 4 nodes and its right subtree has only 2:

```text
          5
        /   \
       3     7
      / \   /
     2   4 6
    /
   1
```

```python
def leaf(v: Any) -> Tree:
    return (v, None, None)

complete7 = (5, (3, (2, leaf(1), None), leaf(4)), (7, leaf(6), None))
print(is_perfectly_balanced(complete7))   # False
print(is_height_balanced(complete7))      # True
print(branch_lengths(complete7))          # [4, 3, 3]
```

The full tested file is `code/K-Augmented-Data-Structures/tree_balance.py`.

:::tip
Checking a definition from scratch costs $O(n)$, which is far too slow to repeat after every insertion. This is why AVL trees *store* the height in every node. After an insertion only the heights along the insertion path can change, so only $O(\log n)$ nodes need to be updated.
:::

## Summary

:::info Added for the Python edition
A comparison of the three ways of describing a good tree shape.
:::

| idea | rule at every node / for the whole tree | used by | worst-case height |
|---|---|---|---|
| perfectly balanced | node counts of left and right subtrees differ by at most 1 | (too expensive to maintain) | about $\log_2 n$ |
| height balanced | heights of left and right subtrees differ by at most 1 | AVL trees | about $1.44 \log_2 n$ |
| branch lengths | no branch is more than twice as long as any other | red-black trees | at most $2 \log_2(n+1)$ |

All three keep the height in $O(\log n)$, so search, insert and delete in the balanced trees are $O(\log n)$.
