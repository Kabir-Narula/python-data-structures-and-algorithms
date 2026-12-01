"""Why a plain BST needs help: sorted input turns it into a "stick".

Uses the plain (non-balancing) BST insertion from the BST chapter and
measures the height of the resulting tree.
"""
from __future__ import annotations

import random
from typing import Any, Iterable, Optional


class Node:
    def __init__(self, data: Any) -> None:
        self.data = data
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None


def build_bst(values: Iterable[Any]) -> Optional[Node]:
    """Iterative plain BST insert (no balancing)."""
    root = None
    for v in values:
        if root is None:
            root = Node(v)
            continue
        curr = root
        while True:
            if v < curr.data:
                if curr.left is None:
                    curr.left = Node(v)
                    break
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = Node(v)
                    break
                curr = curr.right
    return root


def height(root: Optional[Node]) -> int:
    """Height in nodes, computed iteratively so a stick can't overflow the stack."""
    best = 0
    stack = [(root, 1)] if root is not None else []
    while stack:
        node, depth = stack.pop()
        best = max(best, depth)
        for child in (node.left, node.right):
            if child is not None:
                stack.append((child, depth + 1))
    return best


def recursive_height(root: Optional[Node]) -> int:
    if root is None:
        return 0
    return 1 + max(recursive_height(root.left), recursive_height(root.right))


if __name__ == "__main__":
    print(height(build_bst([5, 3, 7, 2, 9, 4, 6, 1, 8])))   # 4
    print(height(build_bst([1, 2, 3, 4, 5, 6, 7, 8, 9])))   # 9

    values = list(range(10_000))
    print(height(build_bst(values)))                        # 10000
    random.seed(1)
    random.shuffle(values)
    print(height(build_bst(values)))                        # about 30

    stick = build_bst(range(5000))
    try:
        recursive_height(stick)
    except RecursionError:
        print("RecursionError: the stick is deeper than Python's recursion limit")
    else:
        raise AssertionError("expected a RecursionError with the default limit")

    assert height(build_bst([5, 3, 7, 2, 9, 4, 6, 1, 8])) == 4
    assert height(build_bst(range(1, 10))) == 9
    assert height(build_bst(range(10_000))) == 10_000
    assert height(build_bst(values)) < 60
    assert height(None) == 0 and recursive_height(None) == 0
    assert recursive_height(build_bst([5, 3, 7, 2, 9, 4, 6, 1, 8])) == 4
    print("all stick demo tests passed")
