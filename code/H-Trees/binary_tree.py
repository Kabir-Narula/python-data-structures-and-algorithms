"""A linked binary tree: every node has a left and a right subtree (either may be empty).

Example tree used in the tests:

            A
          /   \\
         B     C
        / \\     \\
       D   E     F

Height follows the definition in the notes: the number of *nodes* on the
longest path from the root to a leaf (empty tree -> 0, single node -> 1).
"""

from __future__ import annotations

from collections import deque
from typing import Any


class Node:
    """A binary tree node. ``None`` represents an empty subtree."""

    def __init__(self, data: Any, left: Node | None = None,
                 right: Node | None = None) -> None:
        self.data = data
        self.left = left
        self.right = right


def preorder(node: Node | None) -> list[Any]:
    """Node, then left subtree, then right subtree."""
    if node is None:                      # base case: empty tree
        return []
    return [node.data] + preorder(node.left) + preorder(node.right)


def inorder(node: Node | None) -> list[Any]:
    """Left subtree, then node, then right subtree."""
    if node is None:
        return []
    return inorder(node.left) + [node.data] + inorder(node.right)


def postorder(node: Node | None) -> list[Any]:
    """Left subtree, then right subtree, then node."""
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.data]


def level_order(root: Node | None) -> list[Any]:
    """Breadth-first traversal using collections.deque as the queue."""
    result: list[Any] = []
    queue: deque[Node] = deque()
    if root is not None:
        queue.append(root)                # prime the queue
    while queue:
        curr = queue.popleft()
        result.append(curr.data)
        if curr.left is not None:
            queue.append(curr.left)
        if curr.right is not None:
            queue.append(curr.right)
    return result


def height(node: Node | None) -> int:
    """Number of nodes on the longest root-to-leaf path (empty tree -> 0)."""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def depth_of(root: Node | None, target: Any, current_depth: int = 0) -> int:
    """Depth (links from the root) of the first node holding ``target``, or -1."""
    if root is None:
        return -1
    if root.data == target:
        return current_depth
    left = depth_of(root.left, target, current_depth + 1)
    if left != -1:
        return left
    return depth_of(root.right, target, current_depth + 1)


def count_nodes(node: Node | None) -> int:
    """Total number of nodes."""
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def count_leaves(node: Node | None) -> int:
    """Number of nodes with no children."""
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)


def build_example() -> Node:
    """Build the example tree drawn in the module docstring."""
    return Node("A",
                Node("B", Node("D"), Node("E")),
                Node("C", None, Node("F")))


if __name__ == "__main__":
    root = build_example()

    assert preorder(root) == list("ABDECF")
    assert inorder(root) == list("DBEACF")
    assert postorder(root) == list("DEBFCA")
    assert level_order(root) == list("ABCDEF")
    assert height(root) == 3
    assert depth_of(root, "A") == 0
    assert depth_of(root, "C") == 1
    assert depth_of(root, "F") == 2
    assert depth_of(root, "Z") == -1
    assert count_nodes(root) == 6
    assert count_leaves(root) == 3

    # edge cases: empty tree and a single node
    assert preorder(None) == inorder(None) == postorder(None) == level_order(None) == []
    assert height(None) == 0 and count_nodes(None) == 0 and count_leaves(None) == 0
    one = Node(7)
    assert preorder(one) == inorder(one) == postorder(one) == level_order(one) == [7]
    assert height(one) == 1 and count_leaves(one) == 1

    # a "stick" (every node only has a right child) has height == number of nodes
    stick: Node | None = None
    for value in range(5, 0, -1):
        stick = Node(value, None, stick)
    assert height(stick) == 5 and inorder(stick) == [1, 2, 3, 4, 5]

    print("preorder:   ", " ".join(preorder(root)))
    print("inorder:    ", " ".join(inorder(root)))
    print("postorder:  ", " ".join(postorder(root)))
    print("level order:", " ".join(level_order(root)))
    print("height:", height(root))
    print("All binary_tree tests passed.")
