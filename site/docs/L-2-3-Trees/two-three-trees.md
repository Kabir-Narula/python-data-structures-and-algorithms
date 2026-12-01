---
id: two-three-trees
title: "2-3 Trees"
sidebar_position: 52
description: "An introduction to 2-3 Trees"
---

# 2-3 Trees

A 2-3 Tree is a specific form of a B tree. A 2-3 tree is a search tree. However, it is very different from a binary search tree.

Here are the properties of a 2-3 tree:

1. each node has either one value or two values
2. a node with one value is either a leaf node or has exactly two children (non-null). Values in left subtree \< value in node \< values in right subtree
3. a node with two values is either a leaf node or has exactly three children (non-null). Values in left subtree \< first value in node \< values in middle subtree \< second value in node \< value in right subtree.
4. all leaf nodes are at the same level of the tree

:::info Added for the Python edition
Why these properties keep the tree short.
:::

Property 4 is what makes a 2-3 tree balanced. Every path from the root to a leaf has the same length, so the tree can never turn into a "stick". A 2-3 tree with $h$ levels holds at least $2^h - 1$ values (every node has one value and two children) and at most $3^h - 1$ values (every node has two values and three children). Turning that around, a tree holding $n$ values has between $\log_3(n+1)$ and $\log_2(n+1)$ levels, which means search and insert are both $O(\log n)$ no matter what order the data arrives in.

Unlike an AVL or red-black tree, a 2-3 tree never needs rotations. It grows **upward**: the only way it gets taller is when the root splits and a new root is created above it.

## Search

:::info Added for the Python edition
The original notes describe insertion only; this section adds the search algorithm.
:::

Searching works like a binary search tree, except that a node may have two values and three children:

1. Start at the root.
2. If the value is one of the node's values, it has been found.
3. If the node is a leaf, the value is not in the tree.
4. Otherwise go down to the child where the value would belong: the left child if it is smaller than the first value, the right child if it is bigger than the last value, or the middle child if it lies between the two values of a 2-value node.

## Insertion

The insertion algorithm into a two-three tree is quite different from the insertion algorithm into a binary search tree. In a two-three tree, the algorithm will be as follows:

1. If the tree is empty, create a node and put value into the node
2. Otherwise find the leaf node where the value belongs.
3. If the leaf node has only one value, put the new value into the node
4. If the leaf node has more than two values, split the node and promote the median of the three values to parent.
5. If the parent then has three values, continue to split and promote, forming a new root node if necessary

### Example:

Insert 50

![The tree is a single node holding 50](./images/twothree1.png)

Insert 30

![The single node now holds 30 and 50](./images/twothree2.png)

Insert 10

![The node 10 30 50 has three values, so it splits into 10 and 50 and the median 30 is promoted to a new root](./images/twothree3.png)

Insert 70

![70 is added to the leaf holding 50, giving root 30 with children 10 and 50 70](./images/twothree4.png)

Insert 60

![The leaf 50 60 70 splits, 60 is promoted, and the root becomes 30 60 with children 10, 50 and 70](./images/twothree5.png)

:::info Added for the Python edition
A text description of each step in the example above.
:::

| insert | what happens | tree afterwards |
|---|---|---|
| 50 | the tree is empty, so create a node holding 50 | `[50]` |
| 30 | the leaf has only one value, so 30 joins it | `[30 50]` |
| 10 | the leaf would hold `10 30 50`: split into `[10]` and `[50]`, promote the median 30. There is no parent, so 30 becomes a new root | root `[30]`, children `[10]` `[50]` |
| 70 | 70 belongs in the right leaf, which has only one value | root `[30]`, children `[10]` `[50 70]` |
| 60 | the right leaf would hold `50 60 70`: split into `[50]` and `[70]`, promote 60 into the parent | root `[30 60]`, children `[10]` `[50]` `[70]` |

### Splitting all the way to the root

:::info Added for the Python edition
An extra example that continues the one above and shows a split spreading up to the root.
:::

Continuing the example, insert 80 and then 90:

- **Insert 80**: 80 goes into the leaf `[70]`, which becomes `[70 80]`. No split is needed.
- **Insert 90**: the leaf would hold `70 80 90`, so it splits into `[70]` and `[90]` and 80 is promoted into the parent. The parent (the root) would now hold `30 60 80` with four children, so it splits too: `[30]` keeps the two leftmost children (`[10]` and `[50]`), `[80]` keeps the two rightmost (`[70]` and `[90]`), and the median 60 is promoted. The root had no parent, so 60 becomes a new root and the tree grows one level taller.

```text
              [60]
            /      \
        [30]        [80]
       /    \      /    \
    [10]   [50]  [70]   [90]
```

All the leaves are still on the same level, as property 4 requires.

## Python implementation

:::info Added for the Python edition
A complete, tested Python implementation of search and insertion.
:::

Each node stores a sorted Python list of one or two `values` and a list of `children` that is empty for a leaf and holds two or three nodes otherwise. Insertion is recursive. When a node ends up with three values, `_insert` splits it and returns the median together with the two new nodes, and the caller (the parent) inserts them into its own lists. If the split reaches the root, `insert` creates a new root.

```python
from __future__ import annotations

from typing import Any, Iterator, Optional


class TwoThreeTree:
    class Node:
        def __init__(self, values: list[Any],
                     children: Optional[list[TwoThreeTree.Node]] = None) -> None:
            self.values = values                 # 1 or 2 values, sorted
            self.children = children or []       # [] for a leaf, else 2 or 3

        def is_leaf(self) -> bool:
            return not self.children

    def __init__(self) -> None:
        self.root: Optional[TwoThreeTree.Node] = None
        self._size = 0

    @staticmethod
    def _child_index(node: TwoThreeTree.Node, data: Any) -> int:
        """Number of node values smaller than data.

        This is also the index of the child subtree where data belongs:
        0 = left, 1 = middle (or right in a 1-value node), 2 = right.
        """
        i = 0
        while i < len(node.values) and node.values[i] < data:
            i += 1
        return i

    def search(self, data: Any) -> bool:
        curr = self.root
        while curr is not None:
            if data in curr.values:
                return True
            if curr.is_leaf():
                return False
            curr = curr.children[self._child_index(curr, data)]
        return False

    def __contains__(self, data: Any) -> bool:
        return self.search(data)

    def __len__(self) -> int:
        return self._size

    def insert(self, data: Any) -> bool:
        """Insert data; returns False if it was already in the tree."""
        if self.root is None:                    # step 1: empty tree
            self.root = TwoThreeTree.Node([data])
            self._size = 1
            return True
        if self.search(data):
            return False
        split = self._insert(self.root, data)
        if split is not None:                    # the root itself split:
            median, left, right = split          # form a new root
            self.root = TwoThreeTree.Node([median], [left, right])
        self._size += 1
        return True

    def _insert(self, node: TwoThreeTree.Node, data: Any
                ) -> Optional[tuple[Any, TwoThreeTree.Node, TwoThreeTree.Node]]:
        """Insert into node's subtree.

        Returns None if node absorbed the value, or (median, left, right)
        if node overflowed and was split; the caller must then add median
        to its own values with left and right in place of node.
        """
        i = self._child_index(node, data)
        if node.is_leaf():
            node.values.insert(i, data)          # step 3/4: put it in the leaf
        else:
            split = self._insert(node.children[i], data)
            if split is None:
                return None
            median, left, right = split          # child split: take median
            node.values.insert(i, median)
            node.children[i:i + 1] = [left, right]

        if len(node.values) <= 2:
            return None                          # still a valid 2-3 node
        # Three values: split around the median and promote it (step 4/5).
        small, median, large = node.values
        if node.is_leaf():
            left = TwoThreeTree.Node([small])
            right = TwoThreeTree.Node([large])
        else:                                    # 4 children: 2 each side
            left = TwoThreeTree.Node([small], node.children[:2])
            right = TwoThreeTree.Node([large], node.children[2:])
        return median, left, right

    def __iter__(self) -> Iterator[Any]:
        """Values in sorted order: child0, value0, child1, value1, child2."""
        def walk(node: Optional[TwoThreeTree.Node]) -> Iterator[Any]:
            if node is None:
                return
            if node.is_leaf():
                yield from node.values
                return
            for k, value in enumerate(node.values):
                yield from walk(node.children[k])
                yield value
            yield from walk(node.children[-1])
        return walk(self.root)
```

A few Python details worth noticing:

- `node.children[i:i + 1] = [left, right]` uses *slice assignment* to replace the one child that split with the two new nodes in a single step.
- `small, median, large = node.values` unpacks the three values of an overflowing node.
- Because a 2-3 tree has $O(\log n)$ levels, the recursion in `_insert` is only about 20 calls deep even for a million values, far below Python's default recursion limit of 1000.
- Duplicates are ignored, so the tree behaves like a set.

### Usage

```python
t = TwoThreeTree()
for value in [50, 30, 10, 70, 60]:
    t.insert(value)

print(t.shape())   # [[30, 60], [10], [50], [70]]
print(list(t))     # [10, 30, 50, 60, 70]
print(60 in t)     # True
print(65 in t)     # False
```

`shape()` is a small helper in the full file that prints a leaf as its list of values and an internal node as `[values, child, child, ...]`. The full file, `code/L-2-3-Trees/two_three_tree.py`, also contains `height()` and an `is_valid()` method that checks all four properties, along with tests that reproduce the example above, the split-to-root example, sorted input and thousands of random insertions.

## Complexity

:::info Added for the Python edition
A summary of running times.
:::

| operation | 2-3 tree | unbalanced BST (worst case) |
|---|---|---|
| search | $O(\log n)$ | $O(n)$ |
| insert | $O(\log n)$ | $O(n)$ |
| inorder traversal | $O(n)$ | $O(n)$ |
| height | between $\log_3(n+1)$ and $\log_2(n+1)$ | up to $n$ |

2-3 trees are closely related to the trees in the previous chapter. A red-black tree is one way of storing a 2-3-4 tree (a B tree whose nodes hold up to three values) as a binary tree, and *left-leaning* red-black trees represent exactly a 2-3 tree. Real B trees, with hundreds of values per node, are used by databases and file systems because reading one large node from disk costs about the same as reading a small one.

## Practice questions

:::info Added for the Python edition
Some practice questions to check your understanding.
:::

1. Starting from an empty tree, draw the 2-3 tree after inserting 1, 2, 3, 4, 5, 6, 7 in that order. How many levels does it have?
2. What is the smallest and the largest number of values a 2-3 tree with 3 levels can hold?
3. Why can a 2-3 tree never have a leaf that is deeper than another leaf?
4. Insertion into a binary search tree adds a new leaf at the bottom. Where does a 2-3 tree get its new levels from?
5. Add a method `minimum(self)` to `TwoThreeTree` that returns the smallest value. What is its running time?

:::tip Answers

1. Inserting 1, 2, 3 splits and promotes 2. Inserting 4, 5 splits `[3 4 5]` and promotes 4, giving root `[2 4]`. Inserting 6, 7 splits `[5 6 7]`, promoting 6, so the root would hold `2 4 6` and splits, promoting 4. The result is root `[4]`, children `[2]` and `[6]`, and leaves `[1]` `[3]` `[5]` `[7]`: 3 levels.
2. At least $2^3 - 1 = 7$ (all 1-value nodes) and at most $3^3 - 1 = 26$ (all 2-value nodes: $1 + 3 + 9 = 13$ nodes holding 2 values each).
3. New values are only ever added to existing leaves, and a split creates two nodes on the same level as the node that split. The only way to add a level is a root split, which makes every path one longer at the same time.
4. From the top: when the root splits, a new root is created above it.
5. Follow `children[0]` from the root until you reach a leaf, then return `values[0]`. This visits one node per level, so it is $O(\log n)$.

:::
