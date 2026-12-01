"""AVL tree: a binary search tree that stays height balanced.

Conventions follow the course notes:

* height of an empty tree is 0, height of a leaf is 1 (number of nodes on
  the longest path from the node down to a leaf);
* balance of a node = height(right subtree) - height(left subtree), so a
  right-heavy node has a positive balance;
* after every insert/remove each node's balance is -1, 0 or +1.

Each node stores the height of its own subtree. That stored height is the
"augmentation": it lets us compute any node's balance in O(1) instead of
walking the whole subtree.

Duplicate values are ignored (the tree behaves like a set).
"""
from __future__ import annotations

from typing import Any, Iterator, Optional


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

    # ----- rotations ---------------------------------------------------------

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

    # ----- public operations ------------------------------------------------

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

    def height(self) -> int:
        return self._height(self.root)

    def __len__(self) -> int:
        return self._size

    def __contains__(self, data: Any) -> bool:
        return self.search(data)

    def __iter__(self) -> Iterator[Any]:
        """Inorder traversal (values come out sorted)."""
        stack: list[AVLTree.Node] = []
        curr = self.root
        while stack or curr is not None:
            while curr is not None:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            yield curr.data
            curr = curr.right

    # ----- debugging / testing helpers --------------------------------------

    def shape(self) -> Any:
        """Nested tuples (data, balance, left_shape, right_shape); None = empty."""
        def build(n: Optional[AVLTree.Node]) -> Any:
            if n is None:
                return None
            return (n.data, self.balance(n), build(n.left), build(n.right))
        return build(self.root)

    def is_valid(self) -> bool:
        """Check BST order, stored heights and AVL balance at every node."""
        def check(n: Optional[AVLTree.Node], lo: Any, hi: Any) -> int:
            if n is None:
                return 0
            assert lo is None or lo < n.data, "BST order violated"
            assert hi is None or n.data < hi, "BST order violated"
            hl = check(n.left, lo, n.data)
            hr = check(n.right, n.data, hi)
            assert n.height == 1 + max(hl, hr), "stored height is wrong"
            assert abs(hr - hl) <= 1, "node is not height balanced"
            return n.height
        check(self.root, None, None)
        return True


if __name__ == "__main__":
    import random

    # Worked example from the notes: start with the tree 10(5, 20(15, 25)).
    t = AVLTree()
    for v in [10, 5, 20, 15, 25]:
        t.insert(v)
    assert t.shape() == (10, 1, (5, 0, None, None),
                         (20, 0, (15, 0, None, None), (25, 0, None, None)))

    # Insert 30: root 10 reaches +2, child 20 is +1 -> single left rotation.
    t.insert(30)
    assert t.shape() == (20, 0,
                         (10, 0, (5, 0, None, None), (15, 0, None, None)),
                         (25, 1, None, (30, 0, None, None)))

    # Insert 27: node 25 reaches +2, child 30 is -1 -> double rotation.
    t.insert(27)
    assert t.shape() == (20, 0,
                         (10, 0, (5, 0, None, None), (15, 0, None, None)),
                         (27, 0, (25, 0, None, None), (30, 0, None, None)))
    assert list(t) == [5, 10, 15, 20, 25, 27, 30]
    t.is_valid()

    # Usage example shown on the page.
    t = AVLTree()
    for v in [10, 5, 20, 15, 25]:   # the starting tree from the example
        t.insert(v)
    t.insert(30)   # single left rotation at 10
    t.insert(27)   # double rotation at 25
    print(list(t))                  # [5, 10, 15, 20, 25, 27, 30]
    print(t.root.data, t.height())  # 20 3
    assert list(t) == [5, 10, 15, 20, 25, 27, 30]
    assert (t.root.data, t.height()) == (20, 3)

    sorted_tree = AVLTree()
    for v in range(1, 1024):        # sorted input: worst case for a plain BST
        sorted_tree.insert(v)
    print(sorted_tree.height())     # 10
    assert sorted_tree.height() == 10

    # The four rotation cases, each on three nodes.
    cases = {
        "right-right (single left)": [1, 2, 3],
        "left-left (single right)": [3, 2, 1],
        "right-left (double)": [1, 3, 2],
        "left-right (double)": [3, 1, 2],
    }
    for name, order in cases.items():
        t = AVLTree()
        for v in order:
            t.insert(v)
        assert t.shape() == (2, 0, (1, 0, None, None), (3, 0, None, None)), name

    # Sorted input would make a plain BST a "stick"; the AVL tree stays short.
    t = AVLTree()
    for v in range(1, 1024):
        t.insert(v)
    assert t.height() == 10          # perfectly balanced: 2**10 - 1 nodes
    t.is_valid()

    # Edge cases: empty tree, duplicates, removing missing values.
    e = AVLTree()
    assert e.height() == 0 and len(e) == 0 and 5 not in e and list(e) == []
    assert e.remove(5) is False
    assert e.insert(5) and not e.insert(5) and len(e) == 1
    assert e.remove(5) and e.root is None and len(e) == 0

    # Deletion: leaf, one child, two children, and a delete that rotates.
    t = AVLTree()
    for v in [20, 10, 30, 5, 15, 25, 40, 35]:
        t.insert(v)
    t.remove(5)       # leaf
    t.is_valid()
    t.remove(40)      # node with one child (35)
    t.is_valid()
    t.remove(20)      # root with two children -> replaced by successor 25
    assert t.root.data == 25
    t.is_valid()
    t2 = AVLTree()
    for v in [10, 5, 20, 25]:
        t2.insert(v)
    t2.remove(5)      # removing from the shorter side makes 10 reach +2
    assert t2.shape() == (20, 0, (10, 0, None, None), (25, 0, None, None))

    # Deletion where the taller child has balance 0: single rotation, and
    # the subtree does not get shorter.
    t3 = AVLTree()
    for v in [20, 10, 30, 25, 35]:
        t3.insert(v)
    t3.remove(10)
    assert t3.shape() == (30, -1, (20, 1, None, (25, 0, None, None)),
                          (35, 0, None, None))
    t3.is_valid()

    # Practice question answers from the page.
    t = AVLTree()
    for v in range(1, 8):
        t.insert(v)
    leaf = lambda v: (v, 0, None, None)
    assert t.shape() == (4, 0, (2, 0, leaf(1), leaf(3)), (6, 0, leaf(5), leaf(7)))
    t = AVLTree()
    for v in [50, 20, 30]:          # left-right case
        t.insert(v)
    assert t.shape() == (30, 0, (20, 0, None, None), (50, 0, None, None))

    def min_nodes(h: int) -> int:
        return h if h <= 2 else min_nodes(h - 1) + min_nodes(h - 2) + 1
    assert [min_nodes(h) for h in range(1, 5)] == [1, 2, 4, 7]

    # Randomised test against Python's built-in set.
    rng = random.Random(2026)
    t, ref = AVLTree(), set()
    for _ in range(5000):
        v = rng.randrange(500)
        if rng.random() < 0.6:
            assert t.insert(v) == (v not in ref)
            ref.add(v)
        else:
            assert t.remove(v) == (v in ref)
            ref.discard(v)
        assert len(t) == len(ref)
    t.is_valid()
    assert list(t) == sorted(ref)
    assert all((v in t) == (v in ref) for v in range(500))

    print("all AVL tree tests passed")
