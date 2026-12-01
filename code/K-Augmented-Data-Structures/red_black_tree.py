"""Red-black tree with bottom-up insertion, following the course notes.

Colouring rules:
  1. every node is red or black
  2. the root is black
  3. a red node has only black children (no two reds in a row)
  4. every path from the root to a null node (None) has the same number of
     black nodes

None ("null nodes") count as black.

Insertion: insert like a BST as a RED node, then fix two reds in a row:
  P = upper red (parent), C = lower red (child), G = grandparent,
  PS = parent's sibling.
  * PS black -> rotate (zig-zig = single, zig-zag = double) around G, then
                the node that took over G's spot becomes black and G red.
  * PS red   -> G becomes red, P and PS become black, continue from G.
  Finally, if the root is red, make it black.

Duplicate values are ignored (the tree behaves like a set).
"""
from __future__ import annotations

from typing import Any, Iterator, Optional

RED = "r"
BLACK = "b"


class RedBlackTree:
    class Node:
        def __init__(self, data: Any, colour: str = RED,
                     parent: Optional[RedBlackTree.Node] = None) -> None:
            self.data = data
            self.colour = colour
            self.parent = parent
            self.left: Optional[RedBlackTree.Node] = None
            self.right: Optional[RedBlackTree.Node] = None

    def __init__(self) -> None:
        self.root: Optional[RedBlackTree.Node] = None
        self._size = 0

    @staticmethod
    def _colour(node: Optional[RedBlackTree.Node]) -> str:
        """Null nodes (None) are black."""
        return node.colour if node is not None else BLACK

    # ----- rotations (parent pointers make these a little longer) -----------

    def _replace_child(self, old: RedBlackTree.Node,
                       new: RedBlackTree.Node) -> None:
        """Make old's parent point at new instead of old."""
        parent = old.parent
        new.parent = parent
        if parent is None:
            self.root = new
        elif parent.left is old:
            parent.left = new
        else:
            parent.right = new

    def _rotate_left(self, a: RedBlackTree.Node) -> RedBlackTree.Node:
        """A's right child B moves up into A's spot; returns B."""
        b = a.right
        self._replace_child(a, b)
        a.right = b.left
        if b.left is not None:
            b.left.parent = a
        b.left = a
        a.parent = b
        return b

    def _rotate_right(self, a: RedBlackTree.Node) -> RedBlackTree.Node:
        """A's left child B moves up into A's spot; returns B."""
        b = a.left
        self._replace_child(a, b)
        a.left = b.right
        if b.right is not None:
            b.right.parent = a
        b.right = a
        a.parent = b
        return b

    # ----- insertion ---------------------------------------------------------

    def insert(self, data: Any) -> bool:
        """Insert data. Returns False if it was already in the tree."""
        parent = None
        curr = self.root
        while curr is not None:           # regular BST descent
            parent = curr
            if data < curr.data:
                curr = curr.left
            elif curr.data < data:
                curr = curr.right
            else:
                return False              # duplicate
        node = RedBlackTree.Node(data, RED, parent)  # new nodes are red
        if parent is None:
            self.root = node
        elif data < parent.data:
            parent.left = node
        else:
            parent.right = node
        self._size += 1
        self._fix_after_insert(node)
        return True

    def _fix_after_insert(self, c: RedBlackTree.Node) -> None:
        # Loop while there are two red nodes in a row (C and its parent P).
        while c.parent is not None and c.parent.colour == RED:
            p = c.parent
            g = p.parent       # exists: P is red so it is not the root
            ps = g.right if g.left is p else g.left

            if self._colour(ps) == RED:
                # PS red: exchange colours of G and its two children.
                g.colour = RED
                p.colour = BLACK
                ps.colour = BLACK
                c = g          # G is now red; it may clash with its parent
                continue

            # PS black: rotate with G as the root of the rotation.
            if g.left is p:
                if p.right is c:                 # left-right bend: zig-zag
                    self._rotate_left(p)         # first rotation (C and P)
                top = self._rotate_right(g)      # second / only rotation
            else:
                if p.left is c:                  # right-left bend: zig-zag
                    self._rotate_right(p)
                top = self._rotate_left(g)
            # Swap colours of G and the node that took over G's spot.
            top.colour = BLACK
            g.colour = RED
            break              # subtree root is black again: we are done

        self.root.colour = BLACK  # rule 2: root must be black

    # ----- queries -----------------------------------------------------------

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

    def __contains__(self, data: Any) -> bool:
        return self.search(data)

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Any]:
        stack: list[RedBlackTree.Node] = []
        curr = self.root
        while stack or curr is not None:
            while curr is not None:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            yield curr.data
            curr = curr.right

    def height(self) -> int:
        """Number of nodes on the longest root-to-leaf path."""
        def h(n: Optional[RedBlackTree.Node]) -> int:
            return 0 if n is None else 1 + max(h(n.left), h(n.right))
        return h(self.root)

    # ----- testing helpers ---------------------------------------------------

    def shape(self) -> Any:
        """Nested tuples ('value colour', left, right); None = null node."""
        def build(n: Optional[RedBlackTree.Node]) -> Any:
            if n is None:
                return None
            return (f"{n.data}{n.colour}", build(n.left), build(n.right))
        return build(self.root)

    def is_valid(self) -> bool:
        """Assert BST order, parent links and all four colouring rules."""
        assert self._colour(self.root) == BLACK, "rule 2: root must be black"

        def check(n: Optional[RedBlackTree.Node], lo: Any, hi: Any) -> int:
            """Returns the number of black nodes from n down to any None."""
            if n is None:
                return 1                      # null nodes are black
            assert n.colour in (RED, BLACK), "rule 1"
            assert lo is None or lo < n.data, "BST order violated"
            assert hi is None or n.data < hi, "BST order violated"
            for child in (n.left, n.right):
                if child is not None:
                    assert child.parent is n, "bad parent link"
            if n.colour == RED:
                assert self._colour(n.left) == BLACK, "rule 3: red-red"
                assert self._colour(n.right) == BLACK, "rule 3: red-red"
            left_bh = check(n.left, lo, n.data)
            right_bh = check(n.right, n.data, hi)
            assert left_bh == right_bh, "rule 4: black counts differ"
            return left_bh + (n.colour == BLACK)

        check(self.root, None, None)
        return True


if __name__ == "__main__":
    import math
    import random

    # Worked example from the notes: insert 30, 50, 40, 20, 10.
    t = RedBlackTree()
    t.insert(30)                       # red root is recoloured black
    assert t.shape() == ("30b", None, None)
    t.insert(50)                       # parent black: nothing to fix
    assert t.shape() == ("30b", None, ("50r", None, None))
    t.insert(40)                       # PS black, bend -> zig-zag rotation
    assert t.shape() == ("40b", ("30r", None, None), ("50r", None, None))
    t.insert(20)                       # PS (50) red -> recolour, root -> black
    assert t.shape() == ("40b", ("30b", ("20r", None, None), None),
                         ("50b", None, None))
    t.insert(10)                       # PS black, straight -> zig-zig rotation
    assert t.shape() == ("40b",
                         ("20b", ("10r", None, None), ("30r", None, None)),
                         ("50b", None, None))
    t.is_valid()

    # Usage example shown on the page.
    t = RedBlackTree()
    for v in [30, 50, 40, 20, 10]:
        t.insert(v)
    print(t.shape())
    # ('40b', ('20b', ('10r', None, None), ('30r', None, None)), ('50b', None, None))
    print(t.is_valid())   # True

    sorted_tree = RedBlackTree()
    for v in range(1, 1024):
        sorted_tree.insert(v)
    print(sorted_tree.height())   # 18
    assert sorted_tree.height() == 18 and sorted_tree.is_valid()

    # Practice question answers from the page.
    t = RedBlackTree()
    for v in [10, 20, 30]:
        t.insert(v)
    assert t.shape() == ("20b", ("10r", None, None), ("30r", None, None))
    t.insert(40)
    assert t.shape() == ("20b", ("10b", None, None),
                         ("30b", None, ("40r", None, None)))
    t.is_valid()

    # Edge cases.
    e = RedBlackTree()
    assert len(e) == 0 and list(e) == [] and 1 not in e and e.height() == 0
    assert e.insert(1) and not e.insert(1) and len(e) == 1
    e.is_valid()

    # Sorted input stays short: height <= 2 * log2(n + 1).
    t = RedBlackTree()
    n = 10_000
    for v in range(n):
        t.insert(v)
    t.is_valid()
    assert t.height() <= 2 * math.log2(n + 1)
    assert list(t) == list(range(n))

    # Random inserts compared against a set; invariants checked as we go.
    rng = random.Random(7)
    t, ref = RedBlackTree(), set()
    for i in range(3000):
        v = rng.randrange(2000)
        assert t.insert(v) == (v not in ref)
        ref.add(v)
        if i % 100 == 0:
            t.is_valid()
    t.is_valid()
    assert list(t) == sorted(ref) and len(t) == len(ref)
    assert t.height() <= 2 * math.log2(len(t) + 1)
    assert all((v in t) == (v in ref) for v in range(2000))

    print("all red-black tree tests passed")
