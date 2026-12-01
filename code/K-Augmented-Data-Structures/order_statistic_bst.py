"""A binary search tree augmented with subtree sizes.

Each node stores ``size`` = number of nodes in the subtree rooted there.
That one extra integer lets us answer two new questions quickly:

* select(k): the k-th smallest value (k = 0 is the smallest)
* rank(x):   how many values in the tree are smaller than x

Both take O(height) time instead of the O(n) needed to walk the tree in
order. The tree is NOT self-balancing (the AVL and red-black pages show how
to keep the height at O(log n)); the same ``size`` field can be added to
those trees too, as long as rotations update it.

Duplicates are ignored.
"""
from __future__ import annotations

from typing import Any, Optional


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


if __name__ == "__main__":
    import bisect
    import random

    t = OrderStatisticBST()
    for v in [5, 3, 7, 2, 9, 4, 6, 1, 8]:   # the sequence from the notes
        t.insert(v)
    assert len(t) == 9
    assert [t.select(k) for k in range(9)] == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert t.rank(5) == 4 and t.rank(1) == 0 and t.rank(100) == 9
    assert t.rank(4.5) == 4
    print("3rd smallest:", t.select(2))      # 3rd smallest: 3
    print("values below 7:", t.rank(7))      # values below 7: 6

    # Edge cases.
    e = OrderStatisticBST()
    assert len(e) == 0 and e.rank(10) == 0
    for bad in (0, -1):
        try:
            e.select(bad)
        except IndexError:
            pass
        else:
            raise AssertionError("select on empty tree should fail")
    assert e.insert(1) and not e.insert(1) and len(e) == 1

    # Random test against a sorted list.
    rng = random.Random(1)
    t, ref = OrderStatisticBST(), []
    for _ in range(2000):
        v = rng.randrange(5000)
        if t.insert(v):
            bisect.insort(ref, v)
    assert len(t) == len(ref)
    assert all(t.select(i) == ref[i] for i in range(len(ref)))
    for q in range(-1, 5002, 7):
        assert t.rank(q) == bisect.bisect_left(ref, q)

    print("all order statistic BST tests passed")
