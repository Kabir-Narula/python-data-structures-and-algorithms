---
id: intro-to-augmented-data-structures
title: "Augmented Data Structures"
sidebar_position: 48
description: "An introduction to Augmented Data Structures"
---

# Augmented Data Structures

An augmented data structure is a data structure where we add an extra piece of information so that we can achieve better performance. From a user's perspective the augmented data structure works no differently than the non-augmented version.

We will be looking at two augmented data structures in this section and they both help to solve a problem with the basic version of the BST.

Consider the following set of numbers:

5, 3, 7, 2, 9, 4, 6, 1, 8

If we were to insert each of these values in order into a BST using the algorithm we currently have studied, our tree would look like this:

![](./images/balance1.png)

However, suppose we were to create a BST with exactly the same numbers but in the following order instead:

1, 2, 3, 4, 5, 6, 7, 8, 9

The tree created by the insertion algorithm would look like this:

![](./images/balance2.png)

In the first case, the tree looks like tree. In the second case it looks like a stick. The problem of a tree that looks like a stick is that its run time for searching is not log n. its basically a linked list and its performance will match that of a linked list and thus search will perform in O(n) time.

As we cannot know how our data structure will be used, or prevent someone from using our data structure with sorted data, it would be good if we can ensure that no matter how the data comes in, the tree will be tree shaped.

In this chapter we will look at how we can add a little bit of extra information to our tree and use that to help ensure our tree does not turn into a stick no matter how we receive our data.

## Seeing the stick in Python

:::info Added for the Python edition
A small experiment that measures how tall a plain BST gets.
:::

The file `code/K-Augmented-Data-Structures/stick_demo.py` builds plain (non-balancing) binary search trees with the iterative insert from the BST chapter and measures their height (the number of nodes from the root down to the furthest leaf):

```python
print(height(build_bst([5, 3, 7, 2, 9, 4, 6, 1, 8])))   # 4
print(height(build_bst([1, 2, 3, 4, 5, 6, 7, 8, 9])))   # 9

values = list(range(10_000))
print(height(build_bst(values)))                        # 10000
random.seed(1)
random.shuffle(values)
print(height(build_bst(values)))                        # about 30
```

With 10,000 values in sorted order, a search can visit all 10,000 nodes. In random order the height is about 30, close to the $\log_2 10000 \approx 13.3$ of a perfectly balanced tree. Sorted or nearly sorted data is common in practice (IDs, timestamps, data read back from a file that was saved in order), so we can't rely on luck.

Python adds one more problem. The recursive BST functions from the previous chapter make one call per level of the tree, and Python's default recursion limit is about 1000 calls (see `sys.getrecursionlimit()`). On a stick of 5,000 nodes a recursive function such as `recursive_height` raises `RecursionError`. `sys.setrecursionlimit` can raise the limit, but keeping the tree balanced fixes the real problem: a balanced tree with a million nodes is only about 20 levels deep.

## Example: storing subtree sizes

:::info Added for the Python edition
A first, small example of augmentation: a BST where each node also remembers how many nodes are in its subtree.
:::

The AVL and red-black trees later in this chapter store extra information to keep the tree balanced. Augmentation can also make *new operations* fast. Suppose every node stores `size`, the number of nodes in the subtree rooted at that node. Then we can answer:

- `select(k)`: what is the k-th smallest value? (0-based, so `select(0)` is the minimum)
- `rank(x)`: how many values in the tree are smaller than `x`?

Without the augmentation, both questions need an inorder walk through up to $n$ nodes. With it, they follow one path from the root, so they take $O(\text{height})$ time.

The idea behind `select`: if the left subtree has `left_size` nodes, the current node is the `left_size`-th smallest value in this subtree. If `k` is smaller, the answer is in the left subtree. If `k` is larger, skip the left subtree and the current node (`left_size + 1` values) and look for the `(k - left_size - 1)`-th smallest value in the right subtree.

The price of the augmentation is that every operation that changes the tree must keep `size` correct. Insert adds one to the size of every node on the path down to the new leaf:

```python
class OrderStatisticBST:
    class Node:
        def __init__(self, data: Any) -> None:
            self.data = data
            self.left: Optional[OrderStatisticBST.Node] = None
            self.right: Optional[OrderStatisticBST.Node] = None
            self.size = 1  # the augmentation: nodes in this subtree

    def __init__(self) -> None:
        self.root: Optional[OrderStatisticBST.Node] = None

    @staticmethod
    def _size(node: Optional[OrderStatisticBST.Node]) -> int:
        return node.size if node is not None else 0

    def __len__(self) -> int:
        return self._size(self.root)  # O(1) thanks to the augmentation

    def search(self, data: Any) -> bool:
        curr = self.root
        while curr is not None:
            if data < curr.data:
                curr = curr.left
            elif curr.data < data:
                curr = curr.right
            else:
                return True
        return False

    def insert(self, data: Any) -> bool:
        """Insert data; returns False if it was already present."""
        if self.search(data):          # check first so sizes stay correct
            return False
        new_node = OrderStatisticBST.Node(data)
        if self.root is None:
            self.root = new_node
            return True
        curr = self.root
        while True:
            curr.size += 1             # new node ends up below curr
            if data < curr.data:
                if curr.left is None:
                    curr.left = new_node
                    return True
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = new_node
                    return True
                curr = curr.right

    def select(self, k: int) -> Any:
        """Return the k-th smallest value (0-based). Raises IndexError."""
        if not 0 <= k < len(self):
            raise IndexError("select index out of range")
        curr = self.root
        while True:
            left_size = self._size(curr.left)
            if k < left_size:          # answer is in the left subtree
                curr = curr.left
            elif k == left_size:       # exactly left_size values are smaller
                return curr.data
            else:                      # skip left subtree and this node
                k -= left_size + 1
                curr = curr.right

    def rank(self, data: Any) -> int:
        """Number of values in the tree that are strictly less than data."""
        count = 0
        curr = self.root
        while curr is not None:
            if data <= curr.data:
                curr = curr.left
            else:                      # curr and its left subtree are smaller
                count += self._size(curr.left) + 1
                curr = curr.right
        return count
```

Usage, with the numbers from the start of this page:

```python
t = OrderStatisticBST()
for v in [5, 3, 7, 2, 9, 4, 6, 1, 8]:   # the sequence from the notes
    t.insert(v)
print("3rd smallest:", t.select(2))      # 3rd smallest: 3
print("values below 7:", t.rank(7))      # values below 7: 6
```

The full tested file is `code/K-Augmented-Data-Structures/order_statistic_bst.py`. This tree does not balance itself, so on sorted input `select` and `rank` are still $O(n)$. Combining the `size` field with the AVL or red-black balancing on the next pages gives $O(\log n)$ for both. The only extra work is that every rotation must also recompute `size` for the two nodes it moves, the same way an AVL rotation recomputes `height`.

:::tip
Python's standard library has no balanced BST. For many problems you can use a sorted `list` with the `bisect` module instead: `bisect.bisect_left(a, x)` *is* `rank(x)` and `a[k]` is `select(k)`, both fast. Inserting into the middle of a list is $O(n)$ though, because the elements after it have to shift over. Balanced trees win when you need many insertions and deletions mixed with ordered queries.
:::
