"""2-3 tree with search and insertion (split and promote), following the notes.

Every node holds one or two sorted values:
  * a 1-value node is a leaf or has exactly 2 children
  * a 2-value node is a leaf or has exactly 3 children
  * all leaves are on the same level

Insertion always adds the value to a leaf. If that leaf now has three values
it is split into two 1-value nodes and the median is promoted (pushed up)
into the parent. The parent may then overflow and split too; if the root
splits, a new root is created and the tree grows one level taller.

Duplicate values are ignored.
"""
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

    def height(self) -> int:
        """Number of levels (0 for an empty tree)."""
        levels, curr = 0, self.root
        while curr is not None:
            levels += 1
            curr = curr.children[0] if curr.children else None
        return levels

    def shape(self) -> Any:
        """Nested lists: [values, child_shape, ...]; leaves are just values."""
        def build(node: TwoThreeTree.Node) -> Any:
            if node.is_leaf():
                return node.values
            return [node.values] + [build(c) for c in node.children]
        return None if self.root is None else build(self.root)

    def is_valid(self) -> bool:
        """Assert the four 2-3 tree properties from the notes."""
        leaf_depths: set[int] = set()

        def check(node: TwoThreeTree.Node, lo: Any, hi: Any, depth: int) -> None:
            vals = node.values
            assert len(vals) in (1, 2), "node must hold one or two values"
            assert all(a < b for a, b in zip(vals, vals[1:])), "values unsorted"
            assert lo is None or lo < vals[0], "order violated"
            assert hi is None or vals[-1] < hi, "order violated"
            if node.is_leaf():
                leaf_depths.add(depth)
                return
            assert len(node.children) == len(vals) + 1, "wrong child count"
            bounds = [lo] + vals + [hi]
            for k, child in enumerate(node.children):
                check(child, bounds[k], bounds[k + 1], depth + 1)

        if self.root is not None:
            check(self.root, None, None, 0)
        assert len(leaf_depths) <= 1, "leaves are not all on the same level"
        return True


if __name__ == "__main__":
    import math
    import random

    # Worked example from the notes.
    t = TwoThreeTree()
    t.insert(50)
    assert t.shape() == [50]
    t.insert(30)                          # leaf had one value: just add it
    assert t.shape() == [30, 50]
    t.insert(10)                          # 10 30 50 -> split, promote 30
    assert t.shape() == [[30], [10], [50]]
    t.insert(70)
    assert t.shape() == [[30], [10], [50, 70]]
    t.insert(60)                          # 50 60 70 -> split, promote 60
    assert t.shape() == [[30, 60], [10], [50], [70]]
    t.is_valid()
    print(t.shape())                      # [[30, 60], [10], [50], [70]]

    # One more insert that splits all the way up and creates a new root.
    t.insert(80)                          # [70, 80]
    t.insert(90)                          # 70 80 90 -> 80 up -> 30 60 80 -> 60 up
    assert t.shape() == [[60], [[30], [10], [50]], [[80], [70], [90]]]
    assert t.height() == 3
    t.is_valid()

    # Edge cases.
    e = TwoThreeTree()
    assert len(e) == 0 and list(e) == [] and 5 not in e and e.height() == 0
    assert e.shape() is None and e.is_valid()
    assert e.insert(5) and not e.insert(5) and len(e) == 1 and 5 in e

    # Sorted input: height stays between log3(n+1) and log2(n+1).
    t = TwoThreeTree()
    n = 5000
    for v in range(n):
        t.insert(v)
    t.is_valid()
    assert math.log(n + 1, 3) <= t.height() <= math.log2(n + 1)
    assert list(t) == list(range(n))

    # Random inserts compared with a set.
    rng = random.Random(23)
    t, ref = TwoThreeTree(), set()
    for i in range(3000):
        v = rng.randrange(4000)
        assert t.insert(v) == (v not in ref)
        ref.add(v)
        if i % 250 == 0:
            t.is_valid()
    t.is_valid()
    assert list(t) == sorted(ref) and len(t) == len(ref)
    assert all((v in t) == (v in ref) for v in range(4000))

    # Usage example from the page.
    t = TwoThreeTree()
    for value in [50, 30, 10, 70, 60]:
        t.insert(value)
    print(t.shape())   # [[30, 60], [10], [50], [70]]
    print(list(t))     # [10, 30, 50, 60, 70]
    print(60 in t)     # True
    print(65 in t)     # False
    assert list(t) == [10, 30, 50, 60, 70]
    assert 60 in t and 65 not in t

    # Practice question 1: insert 1..7 in order.
    t = TwoThreeTree()
    for v in range(1, 8):
        t.insert(v)
    assert t.shape() == [[4], [[2], [1], [3]], [[6], [5], [7]]]
    assert t.height() == 3

    # Practice question 5: minimum follows children[0] down to a leaf.
    def minimum(tree: TwoThreeTree) -> Any:
        curr = tree.root
        while not curr.is_leaf():
            curr = curr.children[0]
        return curr.values[0]

    assert minimum(t) == 1

    print("all 2-3 tree tests passed")
