"""A general (n-ary) tree where every node can have any number of children.

The example tree built in the tests is the one used in the "Trees" notes:

                A
             /     \\
            B       C
          / | \\    / \\
         D  E  F  G   H
                     / \\
                    I   J

Height follows the definition in the notes: the number of *nodes* on the
longest path from the root to a leaf (so this tree has height 4, a single
node has height 1 and an empty tree has height 0).
"""

from __future__ import annotations

from collections import deque
from typing import Any, Iterator


class TreeNode:
    """A node holding some data and a list of references to its children."""

    def __init__(self, data: Any) -> None:
        self.data = data
        self.children: list[TreeNode] = []

    def add_child(self, child: TreeNode) -> TreeNode:
        """Attach ``child`` below this node and return it (handy for chaining)."""
        self.children.append(child)
        return child

    def is_leaf(self) -> bool:
        """A leaf has only empty subtrees, i.e. no children."""
        return len(self.children) == 0

    def __repr__(self) -> str:
        return f"TreeNode({self.data!r})"


def preorder(node: TreeNode | None) -> list[Any]:
    """Visit a node, then each of its subtrees from left to right."""
    if node is None:
        return []
    result = [node.data]
    for child in node.children:
        result.extend(preorder(child))
    return result


def postorder(node: TreeNode | None) -> list[Any]:
    """Visit each subtree from left to right, then the node itself."""
    if node is None:
        return []
    result: list[Any] = []
    for child in node.children:
        result.extend(postorder(child))
    result.append(node.data)
    return result


def level_order(root: TreeNode | None) -> list[Any]:
    """Breadth-first traversal: all nodes at depth 0, then depth 1, and so on."""
    if root is None:
        return []
    result: list[Any] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        node = queue.popleft()          # O(1), unlike list.pop(0) which is O(n)
        result.append(node.data)
        queue.extend(node.children)
    return result


def levels(root: TreeNode | None) -> list[list[Any]]:
    """Breadth-first traversal that groups the nodes by depth."""
    if root is None:
        return []
    result: list[list[Any]] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        current_level: list[Any] = []
        for _ in range(len(queue)):     # exactly the nodes of the current depth
            node = queue.popleft()
            current_level.append(node.data)
            queue.extend(node.children)
        result.append(current_level)
    return result


def height(node: TreeNode | None) -> int:
    """Number of nodes on the longest root-to-leaf path (empty tree -> 0)."""
    if node is None:
        return 0
    return 1 + max((height(child) for child in node.children), default=0)


def size(node: TreeNode | None) -> int:
    """Total number of nodes in the tree."""
    if node is None:
        return 0
    return 1 + sum(size(child) for child in node.children)


def leaves(node: TreeNode | None) -> list[Any]:
    """Data of every leaf node, from left to right."""
    if node is None:
        return []
    if node.is_leaf():
        return [node.data]
    result: list[Any] = []
    for child in node.children:
        result.extend(leaves(child))
    return result


def find_path(node: TreeNode | None, target: Any) -> list[Any] | None:
    """Return the path (list of node data) from ``node`` down to ``target``.

    Returns ``None`` if ``target`` is not in the tree.
    """
    if node is None:
        return None
    if node.data == target:
        return [node.data]
    for child in node.children:
        path = find_path(child, target)
        if path is not None:
            return [node.data] + path
    return None


def depth(root: TreeNode | None, target: Any) -> int:
    """Distance (number of links) from the root to ``target``; root has depth 0.

    Returns -1 if ``target`` is not in the tree.
    """
    path = find_path(root, target)
    return -1 if path is None else len(path) - 1


def ancestors(root: TreeNode | None, target: Any) -> list[Any]:
    """All nodes reachable by moving only upward from ``target`` (closest first)."""
    path = find_path(root, target)
    return [] if path is None else path[-2::-1]


def iter_preorder(root: TreeNode | None) -> Iterator[Any]:
    """Pre-order traversal without recursion, using an explicit stack."""
    stack: list[TreeNode] = [] if root is None else [root]
    while stack:
        node = stack.pop()
        yield node.data
        # push children right-to-left so the leftmost child is popped first
        stack.extend(reversed(node.children))


def build_notes_tree() -> TreeNode:
    """Build the example tree from the Definitions section of the notes."""
    a = TreeNode("A")
    b = a.add_child(TreeNode("B"))
    c = a.add_child(TreeNode("C"))
    for name in "DEF":
        b.add_child(TreeNode(name))
    c.add_child(TreeNode("G"))
    h = c.add_child(TreeNode("H"))
    h.add_child(TreeNode("I"))
    h.add_child(TreeNode("J"))
    return a


if __name__ == "__main__":
    root = build_notes_tree()

    assert preorder(root) == list("ABDEFCGHIJ")
    assert list(iter_preorder(root)) == preorder(root)
    assert postorder(root) == list("DEFBGIJHCA")
    assert level_order(root) == list("ABCDEFGHIJ")
    assert levels(root) == [["A"], ["B", "C"], ["D", "E", "F", "G", "H"], ["I", "J"]]

    # values quoted in the notes
    assert height(root) == 4
    assert depth(root, "A") == 0
    assert depth(root, "B") == depth(root, "C") == 1
    assert all(depth(root, x) == 2 for x in "DEFGH")
    assert depth(root, "I") == depth(root, "J") == 3
    assert sorted(leaves(root)) == sorted("DEFIJG")
    assert ancestors(root, "I") == ["H", "C", "A"]
    assert find_path(root, "J") == ["A", "C", "H", "J"]
    assert size(root) == 10

    # edge cases: empty tree, single node, missing value
    assert preorder(None) == postorder(None) == level_order(None) == []
    assert levels(None) == [] and list(iter_preorder(None)) == []
    assert height(None) == 0 and size(None) == 0 and leaves(None) == []
    single = TreeNode(42)
    assert height(single) == 1 and leaves(single) == [42] and depth(single, 42) == 0
    assert depth(root, "Z") == -1 and find_path(root, "Z") is None
    assert ancestors(root, "Z") == [] and ancestors(root, "A") == []

    print("preorder:   ", " ".join(preorder(root)))
    print("postorder:  ", " ".join(postorder(root)))
    print("level order:", " ".join(level_order(root)))
    print("height:", height(root))
    print("All general_tree tests passed.")
