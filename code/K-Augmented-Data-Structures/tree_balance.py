"""Checking the balance definitions from the "Tree Balance" page.

A tree is written as nested tuples (data, left, right) with None for an
empty tree, so small examples are easy to type.

* perfectly balanced: at every node, the NUMBER OF NODES in the left and
  right subtrees differ by at most one
* height balanced: at every node, the HEIGHTS of the left and right
  subtrees differ by at most one
* branch lengths: a branch goes from the root to a leaf (counting both)

Each checker visits every node once, so it runs in O(n).
"""
from __future__ import annotations

from typing import Any, Optional

Tree = Optional[tuple[Any, Any, Any]]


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


def leaf(v: Any) -> Tree:
    return (v, None, None)


if __name__ == "__main__":
    # A complete tree with 6 nodes that is perfectly balanced.
    #         4
    #       /   \
    #      2     6
    #     / \   /
    #    1   3 5
    complete6 = (4, (2, leaf(1), leaf(3)), (6, leaf(5), None))
    assert is_perfectly_balanced(complete6)
    assert is_height_balanced(complete6)

    # A complete tree that is not perfectly balanced: the root's left
    # subtree has 4 nodes and the right subtree has 2.
    #          5
    #        /   \
    #       3     7
    #      / \   /
    #     2   4 6
    #    /
    #   1
    complete7 = (5, (3, (2, leaf(1), None), leaf(4)), (7, leaf(6), None))
    assert not is_perfectly_balanced(complete7)
    assert is_height_balanced(complete7)

    # The "stick" from inserting 1, 2, 3 in order into a plain BST.
    stick = (1, None, (2, None, leaf(3)))
    assert not is_perfectly_balanced(stick)
    assert not is_height_balanced(stick)
    assert branch_lengths(stick) == [3]

    # Edge cases: empty tree and a single node satisfy both definitions.
    assert is_perfectly_balanced(None) and is_height_balanced(None)
    assert is_perfectly_balanced(leaf(1)) and is_height_balanced(leaf(1))
    assert branch_lengths(None) == [] and branch_lengths(leaf(1)) == [1]

    assert branch_lengths(complete7) == [4, 3, 3]
    print(is_perfectly_balanced(complete7))   # False
    print(is_height_balanced(complete7))      # True
    print(branch_lengths(complete7))          # [4, 3, 3]
    print("all tree balance tests passed")
