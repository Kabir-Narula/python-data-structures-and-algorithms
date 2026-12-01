---
id: avl
title: "AVL Trees"
sidebar_position: 50
description: "AVL trees"
---

# AVL Trees

An AVL tree creates and maintains a ***height balanced*** binary search tree. A height balanced tree is either empty or the height of the left and right subtrees differ by no more than 1. A height balanced tree is at most 44% taller than a perfectly balanced tree and thus, a search through a height balanced tree is O(log n). Insert and delete can also be done in O(log n) time.

## Height Balance

AVL trees work by ensuring that the tree is height balanced after an operation. It does this by storing the height of every subtree in its root. The storing of this height is the augmentation... we add this extra bit of info to every node and ensure its correctness after each operation that might modify a tree. We can then use this information to ensure that our tree is height balanced. By knowing how tall each subtree is, we can tell whether or not any subtree is too tall by calculating the balance from the height.

The balance of any node is calculated as:

```text
Node's balance = height of right - height of left
     of node      subtree             subtree
```

When a tree is height balanced the balance of every node is either -1, 0 or +1

In an AVL tree, whenever we do any operation that may modify the tree, we ensure that no node's balance ends up as anything other than -1, 0 or +1.

Note that storing of the height in each node is essential. We cannot calculate the height as finding the height of a tree with n nodes is O(n)

The height balance of a node is calculated as follows:

:::info Added for the Python edition
The height and balance calculations written in Python.
:::

In Python, each node gets one extra attribute, `height`, next to `data`, `left` and `right`. As in the trees chapter, height counts nodes: a leaf has height 1 and an empty subtree (`None`) has height 0. Because the height is stored, reading it, recomputing it from the two children, and calculating the balance are all $O(1)$:

```python
class AVLTree:
    class Node:
        def __init__(self, data: Any, left: Optional[AVLTree.Node] = None,
                     right: Optional[AVLTree.Node] = None) -> None:
            self.data = data
            self.left = left
            self.right = right
            self.height = 1  # a new node is a leaf

    def __init__(self) -> None:
        self.root: Optional[AVLTree.Node] = None
        self._size = 0

    # ----- helpers that read the augmentation -------------------------------

    @staticmethod
    def _height(node: Optional[AVLTree.Node]) -> int:
        """Stored height of a subtree (0 for an empty tree). O(1)."""
        return node.height if node is not None else 0

    @staticmethod
    def _update_height(node: AVLTree.Node) -> None:
        """Recompute node.height from its children's stored heights. O(1)."""
        node.height = 1 + max(AVLTree._height(node.left),
                              AVLTree._height(node.right))

    @staticmethod
    def balance(node: Optional[AVLTree.Node]) -> int:
        """Height balance = height of right subtree - height of left."""
        if node is None:
            return 0
        return AVLTree._height(node.right) - AVLTree._height(node.left)
```

Whether an empty tree counts as height 0 or -1 (some textbooks count edges instead of nodes) does not matter for AVL trees. The balance is a *difference* of two heights, so it comes out the same either way.

## Height Balance Implication

Recall that the following is the node's balance formula:

```text
Node's balance = height of right - height of left
    of node      subtree             subtree
```

The above formula means that if the right subtree is taller, the height balance of the node will be positive. If the left subtree is taller, the balance of the node will be negative.

![](./images/avl1.png)

## Insertion

Insertion in AVL tree starts out similar to regular binary search trees. That is we do the following:

- Find the appropriate empty subtree where new value should go by comparing with values in the tree.
- Create a new node at that empty subtree.
- New node is a leaf and thus will have a height balance of 0
- go back to the parent and adjust the height balance.
- If the height balance of a node is ever more than 1 or less than -1, the subtree at that node will have to go through a rotation in order to fix the height balance. The process continues until we are back to the root.
- **NOTE: The adjustment must happen from the bottom up**

### Example

Suppose we start with the following tree (value on top is the value, value on bottom is the height balance)

![](./images/avl1.png)

#### Insert 30

At this point, we have adjusted all the height balances along the insertion path and we note that the root node has a height balance of 2 which means the tree is not height balanced at the root.

In order to fix our tree, we will need to perform a rotation

![](./images/avl2.png)

#### Insert 27

We start with our tree:

![](./images/avl5.png)

Now we find the correct place in the tree and insert the new node and fix the height balances

![](./images/avl6.png)

Now, as we reach node 25 and see that it the height balance is +2. If we then look at it's child's height balance we find that it is -1. As the signs are different, it indicates that we need a double rotation. Different signs indicate that the unbalance is in different directions so we need to do a rotation to make it the same direction then another to fix the unbalance.

![](./images/avl7.png)

## Why does this work?

### Single Rotation

We always fix nodes starting from the insertion point back to the root. Thus, any node in the insertion path further towards leaf nodes must already be fixed.

Consider the following idea of what an avl tree looks like:

![](./images/avl3.png)

In this diagram, we have two nodes A and B and we see their height balance. We know that the subtrees X, Y and Z are valid avl trees because they would have been fixed as we process our tree back to the root.

From here we also know that:

```text
all values  <  A  <  all values  <  B  <  all values
in X                     in Y                in Z
```

While we don't know how tall X, Y and Z are, we know their relative heights because we know the height balance.

Thus, if X has a height of h, B must be h+2 tall because the height balance at A is +2. This means that the right subtree at B is 2 taller than A.

Continuing on, we know that Z is the taller of the two subtrees of B because the height balance is +1, and thus Z must be h+1 tall while Y must be h tall.

A rotation repositions B as the root of the tree, makes node A the left child of B. Make Y the right child of A.

Given that X, Y and Z are unchanged, the height balance at A and B will become 0.

![](./images/avl4.png)

The mirror of the above is true for single left rotation

### Double Rotations

A similar explanation of why double rotations work can be reasoned out by looking at the following tree:

![](./images/avl8.png)

We know that W, X, Y and Z are all valid avl trees. We also know the following about the values in each of the trees and nodes

```text
all              all               all          all
values  <  A  <  values  <  C  <  values < B <  values
in W              in X             in Y          in Z
```

Now... we know the height balance of A and B (off balance node and child) we do not know the exact height balance of C. However, we do know that it is a valid avl tree, so C's height balance must be either -1, 0 or +1.

So, if C's height balance is 0, then both x and y will have height of h.

if C's height balance is +1 then y will be h and x would be h-1

if C's height balance is -1 then x would be h and y would h-1

Perform a double rotation:

![](./images/avl9.png)

After the rotation is completed, notice that the position of the subtrees W,X, Y and Z along with the nodes A, B and C are placed in a way where their ordering is properly maintained.

Furthermore, The height balance of C becomes 0 regardless of what it was initially. The final height balance of A and B depends on what the original height balance of C was:

| original height balance of C | height of X | height of Y | final height balance of A | final height balance of B |
|---|---|---|---|---|
| -1 | h | h-1 | 0 | +1 |
| 0 | h | h | 0 | 0 |
| +1 | h-1 | h | -1 | 0 |

## Python implementation: rotations and insertion

:::info Added for the Python edition
A complete, tested Python implementation of AVL insertion with all four rotation cases.
:::

### Rotations

A rotation only changes a few references. Look at the single rotation diagram above: B moves up into A's spot, A becomes B's left child, and B's old left subtree Y becomes A's right subtree. X, Y and Z themselves are not touched, so only the heights of A and B need to be recomputed. A is now below B, so its height must be fixed *first*, because B's new height depends on it.

Instead of changing the parent's reference directly, each rotation function *returns* the new root of the subtree, and the caller stores it (for example `node.right = AVLTree._rotate_right(node.right)`). This is the same "return the new subtree" pattern as the recursive BST insert, and it means the functions don't need parent references.

```python
    @staticmethod
    def _rotate_left(a: AVLTree.Node) -> AVLTree.Node:
        r"""Single left rotation around A (A is right-heavy).

              A                 B
             / \               / \
            X   B     ==>     A   Z
               / \           / \
              Y   Z         X   Y
        """
        b = a.right
        a.right = b.left       # Y becomes A's right subtree
        b.left = a             # A becomes B's left child
        AVLTree._update_height(a)  # A is now lower, so fix it first
        AVLTree._update_height(b)
        return b               # B is the new root of this subtree

    @staticmethod
    def _rotate_right(a: AVLTree.Node) -> AVLTree.Node:
        """Single right rotation around A (mirror of _rotate_left)."""
        b = a.left
        a.left = b.right
        b.right = a
        AVLTree._update_height(a)
        AVLTree._update_height(b)
        return b
```

### Choosing the rotation

`_rebalance` is called on every node along the insertion path, from the bottom up. It first recomputes the node's height and then follows the rule from the examples above. If the node's balance is +2 or -2, compare its sign with the sign of the taller child's balance. The same sign means a single rotation. Different signs mean a double rotation: first rotate the child so the imbalance points in one direction, then rotate the node itself.

| node's balance | taller child's balance | case | fix |
|---|---|---|---|
| +2 | +1 (or 0) | right-right | single left rotation at the node |
| +2 | -1 | right-left | right rotation at the right child, then left rotation at the node |
| -2 | -1 (or 0) | left-left | single right rotation at the node |
| -2 | +1 | left-right | left rotation at the left child, then right rotation at the node |

After an insertion the child's balance is never 0. It can be 0 after a deletion, and a single rotation is correct in that case.

```python
    @staticmethod
    def _rebalance(node: AVLTree.Node) -> AVLTree.Node:
        """Fix node's height and, if its balance is +/-2, rotate.

        Returns the root of the (possibly new) subtree.
        """
        AVLTree._update_height(node)
        bal = AVLTree.balance(node)
        if bal == 2:                               # right side too tall
            if AVLTree.balance(node.right) < 0:    # signs differ: right-left case
                node.right = AVLTree._rotate_right(node.right)  # double rotation part 1
            return AVLTree._rotate_left(node)      # single left / double part 2
        if bal == -2:                              # left side too tall
            if AVLTree.balance(node.left) > 0:     # signs differ: left-right case
                node.left = AVLTree._rotate_left(node.left)
            return AVLTree._rotate_right(node)
        return node
```

### Insert

Insertion is the recursive BST insert with one extra line: on the way back up from the new leaf, each call passes its subtree to `_rebalance`. Because the recursion returns from the bottom of the tree first, this gives exactly the "adjustment must happen from the bottom up" order the notes require. Duplicate values are ignored, so the tree behaves like a set.

```python
    def insert(self, data: Any) -> bool:
        """Insert data. Returns False (and changes nothing) if already present."""
        if self.search(data):
            return False
        self.root = self._insert(self.root, data)
        self._size += 1
        return True

    def _insert(self, subtree: Optional[AVLTree.Node],
                data: Any) -> AVLTree.Node:
        """Insert into subtree and return the subtree's (possibly new) root."""
        if subtree is None:            # found the empty subtree: new leaf
            return AVLTree.Node(data)
        if data < subtree.data:
            subtree.left = self._insert(subtree.left, data)
        else:
            subtree.right = self._insert(subtree.right, data)
        # On the way back up (bottom up), fix heights and rotate if needed.
        return self._rebalance(subtree)

    def search(self, data: Any) -> bool:
        """Iterative BST search: O(log n) because the tree is balanced."""
        curr = self.root
        while curr is not None:
            if data < curr.data:
                curr = curr.left
            elif curr.data < data:
                curr = curr.right
            else:
                return True
        return False
```

Recursion is safe here, unlike in a plain BST. An AVL tree with a million nodes is at most about 28 levels tall, far below Python's default recursion limit of 1000.

### Usage: the examples from these notes

The tests in `code/K-Augmented-Data-Structures/avl_tree.py` build the starting tree from the example and check that inserting 30 and then 27 produces exactly the trees drawn above, with the same balances at every node. They also check all four rotation cases, deletion, and thousands of random inserts and removals against Python's built-in `set`:

```python
t = AVLTree()
for v in [10, 5, 20, 15, 25]:   # the starting tree from the example
    t.insert(v)
t.insert(30)   # single left rotation at 10
t.insert(27)   # double rotation at 25
print(list(t))                  # [5, 10, 15, 20, 25, 27, 30]
print(t.root.data, t.height())  # 20 3

sorted_tree = AVLTree()
for v in range(1, 1024):        # sorted input: worst case for a plain BST
    sorted_tree.insert(v)
print(sorted_tree.height())     # 10
```

The sorted input that turned a plain BST into a 1023-node stick produces a perfectly balanced AVL tree of height 10. (`list(t)` works because the full class defines `__iter__` as an inorder traversal.)

## Deletion

The deletion algorithm for AVL trees must also keep the tree height balanced. This section will look at how deletion works.

The deletion algorithm does the following:

- In general follow BST deletion rules.
  
  - if node is leaf delete node, set the parent's reference to it to `None`
  - if node has one child, have parent point to only child
  - if node has two children replace deleted node with inorder successor
- Because a deletion could potentially shorten a tree, we might need to adjust the tree. Starting with the deleted node (which may not actually be the node that contains the value we are getting rid of... more on this later) work our way back up to root, fix the height/balance info and rotate as needed.

The rest of this section will look at how it works

### Deletion always removes a leaf node

Deletion always removes a leaf node. The previous statement may seem a bit odd because it seems like it can't be true, but it is. Note that node being removed isn't necessarily the node where value being removed was originally found. Lets consider the three deletion cases to explain why it is true:

#### Value is found in a leaf node

In this case, clearly the node to be removed is a leaf as we found it there. Thus, we get rid of it, adjust our height/balance values going back up the tree

#### Value is in a node with exactly one child

A node with only one child means that the only child is a leaf. The reason for this is because our tree is height balanced to start with. If the only child had a child, the node wouldn't have been height balanced as illustrated in the following diagram:

![](./images/avldelete1.png)

Thus, what effectively happens is that we end up with a tree that is shaped like we were removing B

#### Value is in a node with exactly two children

The algorithm to remove a node with two children is to replace the node with its inorder successor node. This node is found by going one node to the right then going left until you can't. The inorder successor itself can only have a right child (if it had a left child it wouldn't be the inorder successor). As with the case of nodes with only one child, the inorder successor's right child must be a leaf because the inorder successor must have been height balanced before the deletion operation.

![](./images/avldelete2.png)

### Fixing the tree

When will we need to fix the tree?

Clearly if the deletion doesn't shorten its subtree, there is nothing that needs to be done.

Thus, we only need to consider what happens if deleting the node causes the tree to shorten. In the examples below we only consider those situations.

Let us consider the following. In each case, B is the node being removed, A is some node along the path to B

#### Balance of A was initially 0

Suppose that A initially had a balance of 0. Removing B, shortened the blue subtree. However, as the balance was 0 at A, A's balance will simply go either to +/- 1. No rotation needed. Also not only was no rotation needed, the height of the tree at A is actually exactly the same as it was before the deletion and thus, we can stop fixing the tree as nodes further up will not be affected

![](./images/avldelete3.png)

#### Balance of A was initially +/-1

Two things can occur. In the first case our node comes from the taller of the subtrees tree and it causes the tree to shorten.

![](./images/avldelete4.png)

If that is the case then we do not have to do any rotations at A because A's balance will become 0. However, the subtree with root A did get shorter, so we must continue going up the tree as other nodes further up may require a rotation

The second case is when we take out a node from the shorter subtree:

![](./images/avldelete5.png)

If we did this then our balance will go to +/- 2. This would require rebalancing. Like an insertion, rebalancing is simply a matter of applying a single or double rotation. We simply need to follow the same rules and perform the rotation

After a rebalancing a node the subtree might have become shorter than it was because of the rotation, and thus we may need to go further up the tree to fix it.

## Python implementation: deletion

:::info Added for the Python edition
A tested Python implementation of AVL deletion.
:::

Deletion in Python follows the BST deletion rules above, and then calls the same `_rebalance` used by insertion on every node on the way back up to the root. In Python there is no explicit "delete node" step. Once no reference points at the removed node, Python's garbage collector frees its memory automatically. Returning `subtree.right` or `subtree.left` from the recursive call is what makes the parent stop referring to the removed node.

```python
    def remove(self, data: Any) -> bool:
        """Remove data. Returns False if it was not in the tree."""
        if not self.search(data):
            return False
        self.root = self._remove(self.root, data)
        self._size -= 1
        return True

    def _remove(self, subtree: AVLTree.Node,
                data: Any) -> Optional[AVLTree.Node]:
        """Remove data (known to be present) from subtree; return new root."""
        if data < subtree.data:
            subtree.left = self._remove(subtree.left, data)
        elif subtree.data < data:
            subtree.right = self._remove(subtree.right, data)
        else:
            if subtree.left is None:   # leaf or only a right child
                return subtree.right
            if subtree.right is None:  # only a left child
                return subtree.left
            # Two children: copy the inorder successor's value here, then
            # remove the successor (which has no left child) from the right.
            successor = subtree.right
            while successor.left is not None:
                successor = successor.left
            subtree.data = successor.data
            subtree.right = self._remove(subtree.right, successor.data)
        # Fix heights and rotate on the way back up to the root.
        return self._rebalance(subtree)
```

This simple version calls `_rebalance` all the way back to the root instead of stopping early when a subtree's height stops changing. That is still $O(\log n)$, because the path has $O(\log n)$ nodes and `_rebalance` is $O(1)$ when no rotation is needed.

Two deletion examples from the tests:

- Removing 5 from the tree 10(5, 20(-, 25)) leaves 10 with a balance of +2 and its child 20 with +1. A single left rotation gives 20(10, 25).
- Removing 10 from 20(10, 30(25, 35)) leaves 20 with +2, but its child 30 now has balance **0**. That cannot happen after an insertion. A single left rotation is still correct and gives 30(20(-, 25), 35), with balances -1 at 30 and +1 at 20. In this case the rotated subtree is *not* shorter than before the deletion.

## Summary

:::info Added for the Python edition
Running times and practice questions for AVL trees.
:::

| operation | AVL tree | plain BST (worst case) |
|---|---|---|
| search | $O(\log n)$ | $O(n)$ |
| insert | $O(\log n)$, at most one single or double rotation | $O(n)$ |
| delete | $O(\log n)$, possibly one rotation per level | $O(n)$ |
| height | below $1.44 \log_2(n+2)$ | up to $n$ |
| extra memory | one integer (`height`) per node | none |

Compared with red-black trees (next page), AVL trees are more strictly balanced, so searches are slightly faster, but insertions and deletions may do more rebalancing work.

### Practice questions

1. Insert 1, 2, 3, 4, 5, 6, 7 in that order into an empty AVL tree. Draw the tree after each insertion and name every rotation you perform.
2. Insert 50, 20, 30 into an empty AVL tree. Which of the four cases occurs? What is the final tree?
3. What is the smallest number of nodes in an AVL tree of height 4 (counting nodes, so a single node has height 1)?
4. Why must `_rotate_left` update the height of `a` before the height of `b`?
5. A sorted Python `list` searched with the `bisect` module also keeps data in order and finds values in $O(\log n)$. What does an AVL tree offer that a sorted Python list does not?

:::tip Answers

1. Inserting 3 causes a single left rotation at 1, giving 2(1, 3). Inserting 5 causes a single left rotation at 3, giving 2(1, 4(3, 5)). Inserting 6 causes a single left rotation at the root 2, giving 4(2(1, 3), 5(-, 6)). Inserting 7 causes a single left rotation at 5, giving the perfectly balanced tree 4(2(1, 3), 6(5, 7)).
2. 50 has balance -2 and its left child 20 has balance +1: the left-right case. A left rotation at 20 and then a right rotation at 50 give 30(20, 50).
3. 7. The minimum is $N(h) = N(h-1) + N(h-2) + 1$ with $N(1) = 1$ and $N(2) = 2$, so $N(3) = 4$ and $N(4) = 7$.
4. After the rotation `a` is a child of `b`, so `b`'s height is computed from `a`'s height. If `b` were updated first, it would use `a`'s old height.
5. Inserting into or deleting from the middle of a Python `list` is $O(n)$, because every element after it has to shift over. An AVL tree does both in $O(\log n)$ while keeping the data sorted.

:::
