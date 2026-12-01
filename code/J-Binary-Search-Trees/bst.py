"""A complete binary search tree (BST), following the BST chapter of the notes.

Both iterative and recursive versions of the main operations are provided,
using the method names shown in the notes:

* insert / recursive_insert (+ helper ins)
* search / search_recursive (+ helper r_search)   -> return the node or None
* breadth_first_print, inorder_print, pre_order_print, post_order_print
* remove / remove_recursive (all three removal cases)
* height, depth, copy, clear / destroy (the Python stand-in for the C++ destructor)

Values equal to a node's value are inserted into its right subtree, exactly
like the code in the notes.
"""

from __future__ import annotations

from collections import deque
from typing import Any, Iterable, Iterator


class BST:
    class Node:
        # Node's init function
        def __init__(self, data=None, left=None, right=None):
            self.data = data
            self.left = left
            self.right = right

    # BST's init function
    def __init__(self):
        self.root = None

    # ------------------------------------------------------------------
    # Iterative methods
    # ------------------------------------------------------------------
    def insert(self, data):
        if self.root is None:
            self.root = BST.Node(data)
        else:
            # curr points to the variable we are currently looking at
            curr = self.root
            inserted = False

            while not inserted:
                if data < curr.data:
                    if curr.left is not None:
                        curr = curr.left
                    else:
                        curr.left = BST.Node(data)
                        inserted = True
                else:
                    if curr.right is not None:
                        curr = curr.right
                    else:
                        curr.right = BST.Node(data)
                        inserted = True

    def search(self, data):
        curr = self.root

        while curr is not None:
            if data < curr.data:
                curr = curr.left
            elif data > curr.data:
                curr = curr.right
            else:
                return curr

        return None

    def breadth_first_print(self):
        the_nodes = deque()

        if self.root is not None:
            the_nodes.append(self.root)

        while the_nodes:
            curr = the_nodes.popleft()

            if curr.left is not None:
                the_nodes.append(curr.left)
            if curr.right is not None:
                the_nodes.append(curr.right)

            print(curr.data, end=" ")
        print()

    def breadth_first(self) -> list[Any]:
        """Same traversal as breadth_first_print, but returns a list."""
        result = []
        the_nodes = deque([self.root] if self.root is not None else [])
        while the_nodes:
            curr = the_nodes.popleft()
            result.append(curr.data)
            if curr.left is not None:
                the_nodes.append(curr.left)
            if curr.right is not None:
                the_nodes.append(curr.right)
        return result

    def remove(self, data) -> bool:
        """Remove one node holding ``data``. Returns False if it isn't there."""
        parent = None
        curr = self.root
        # find the node to remove, remembering its parent
        while curr is not None and curr.data != data:
            parent = curr
            curr = curr.left if data < curr.data else curr.right
        if curr is None:
            return False

        if curr.left is not None and curr.right is not None:
            # case 3: two children. Find the inorder successor: go right once,
            # then as far left as possible. It never has a left child.
            succ_parent = curr
            succ = curr.right
            while succ.left is not None:
                succ_parent = succ
                succ = succ.left
            if succ_parent is not curr:
                # successor's parent adopts the successor's right child
                succ_parent.left = succ.right
                succ.right = curr.right
            succ.left = curr.left
            replacement = succ          # promote the successor into curr's place
        else:
            # case 1 (leaf): replacement is None
            # case 2 (one child): replacement is that child
            replacement = curr.left if curr.left is not None else curr.right

        if parent is None:
            self.root = replacement
        elif parent.left is curr:
            parent.left = replacement
        else:
            parent.right = replacement
        # nothing references curr any more, so Python's garbage collector frees it
        return True

    def inorder_iterative(self) -> list[Any]:
        """Inorder traversal with an explicit stack instead of recursion."""
        result = []
        stack = []
        curr = self.root
        while stack or curr is not None:
            while curr is not None:      # go as far left as possible
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            result.append(curr.data)
            curr = curr.right
        return result

    def height_iterative(self) -> int:
        """Height (number of levels) by counting levels breadth-first."""
        levels = 0
        level = deque([self.root] if self.root is not None else [])
        while level:
            levels += 1
            for _ in range(len(level)):
                node = level.popleft()
                if node.left is not None:
                    level.append(node.left)
                if node.right is not None:
                    level.append(node.right)
        return levels

    # ------------------------------------------------------------------
    # Recursive methods
    # ------------------------------------------------------------------
    def r_search(self, data, subtree):
        if subtree is None:
            return None
        else:
            if data < subtree.data:
                return self.r_search(data, subtree.left)
            elif data > subtree.data:
                return self.r_search(data, subtree.right)
            else:
                return subtree

    def search_recursive(self, data):
        return self.r_search(data, self.root)

    def ins(self, data, subtree):
        if subtree is None:
            return BST.Node(data)
        elif data < subtree.data:
            subtree.left = self.ins(data, subtree.left)
            return subtree
        else:
            subtree.right = self.ins(data, subtree.right)
            return subtree

    def recursive_insert(self, data):
        self.root = self.ins(data, self.root)

    def print_inorder(self, subtree):
        if subtree is not None:
            self.print_inorder(subtree.left)
            print(subtree.data, end=" ")
            self.print_inorder(subtree.right)

    def inorder_print(self):
        self.print_inorder(self.root)
        print("")

    def print_preorder(self, subtree):
        if subtree is not None:
            print(subtree.data, end=" ")
            self.print_preorder(subtree.left)
            self.print_preorder(subtree.right)

    def pre_order_print(self):
        self.print_preorder(self.root)
        print("")

    def print_postorder(self, subtree):
        if subtree is not None:
            self.print_postorder(subtree.left)
            self.print_postorder(subtree.right)
            print(subtree.data, end=" ")

    def post_order_print(self):
        self.print_postorder(self.root)
        print("")

    def _collect(self, subtree, order: str, out: list[Any]) -> None:
        """Append the values of ``subtree`` to ``out`` in pre/in/post order."""
        if subtree is not None:
            if order == "pre":
                out.append(subtree.data)
            self._collect(subtree.left, order, out)
            if order == "in":
                out.append(subtree.data)
            self._collect(subtree.right, order, out)
            if order == "post":
                out.append(subtree.data)

    def preorder(self) -> list[Any]:
        out: list[Any] = []
        self._collect(self.root, "pre", out)
        return out

    def inorder(self) -> list[Any]:
        out: list[Any] = []
        self._collect(self.root, "in", out)
        return out

    def postorder(self) -> list[Any]:
        out: list[Any] = []
        self._collect(self.root, "post", out)
        return out

    def r_remove(self, data, subtree):
        """Remove ``data`` from ``subtree``; return the (possibly new) subtree root."""
        if subtree is None:
            return None                                  # not found: nothing changes
        if data < subtree.data:
            subtree.left = self.r_remove(data, subtree.left)
        elif data > subtree.data:
            subtree.right = self.r_remove(data, subtree.right)
        else:
            if subtree.left is None:                     # leaf, or right child only
                return subtree.right
            if subtree.right is None:                    # left child only
                return subtree.left
            # two children: detach the inorder successor and promote it
            succ = subtree.right
            while succ.left is not None:
                succ = succ.left
            succ.right = self.r_remove_min(subtree.right)
            succ.left = subtree.left
            return succ
        return subtree

    def r_remove_min(self, subtree):
        """Unlink the smallest node of a non-empty ``subtree``; return new root."""
        if subtree.left is None:
            return subtree.right
        subtree.left = self.r_remove_min(subtree.left)
        return subtree

    def remove_recursive(self, data) -> bool:
        found = self.search(data) is not None
        self.root = self.r_remove(data, self.root)
        return found

    def r_height(self, subtree):
        if subtree is None:
            return 0
        return 1 + max(self.r_height(subtree.left), self.r_height(subtree.right))

    def height(self):
        return self.r_height(self.root)

    def depth(self, data):
        """Number of links from the root to the node holding ``data`` (-1 if absent)."""
        curr = self.root
        d = 0
        while curr is not None:
            if data < curr.data:
                curr = curr.left
            elif data > curr.data:
                curr = curr.right
            else:
                return d
            d += 1
        return -1

    def r_copy(self, subtree):
        if subtree is None:
            return None
        return BST.Node(subtree.data,
                        self.r_copy(subtree.left),
                        self.r_copy(subtree.right))

    def copy(self):
        new_tree = BST()
        new_tree.root = self.r_copy(self.root)
        return new_tree

    def destroy(self, subtree):
        if subtree is not None:
            self.destroy(subtree.left)
            self.destroy(subtree.right)
            # unlink the children; once nothing refers to a node, it is freed
            subtree.left = None
            subtree.right = None

    def clear(self):
        self.destroy(self.root)
        self.root = None

    def r_count(self, subtree):
        if subtree is None:
            return 0
        return 1 + self.r_count(subtree.left) + self.r_count(subtree.right)

    # ------------------------------------------------------------------
    # Pythonic conveniences
    # ------------------------------------------------------------------
    def __len__(self) -> int:
        return self.r_count(self.root)

    def __contains__(self, data) -> bool:
        return self.search(data) is not None

    def __iter__(self) -> Iterator[Any]:
        """Iterate over the values in sorted (inorder) order."""
        return iter(self.inorder_iterative())

    def min(self):
        if self.root is None:
            raise ValueError("min() of an empty BST")
        curr = self.root
        while curr.left is not None:
            curr = curr.left
        return curr.data

    def max(self):
        if self.root is None:
            raise ValueError("max() of an empty BST")
        curr = self.root
        while curr.right is not None:
            curr = curr.right
        return curr.data


def bst_from(values: Iterable[Any]) -> BST:
    """Build a BST by inserting ``values`` in the given order."""
    tree = BST()
    for v in values:
        tree.insert(v)
    return tree


def is_valid_bst(node, low=None, high=None) -> bool:
    """Check the BST ordering rule for every subtree (equal values go right)."""
    if node is None:
        return True
    if low is not None and node.data < low:
        return False
    if high is not None and node.data >= high:
        return False
    return is_valid_bst(node.left, low, node.data) and is_valid_bst(node.right, node.data, high)


# insertion order that rebuilds the tree drawn in the notes (bst9.png)
NOTES_TREE = [4, 2, 8, 1, 3, 6, 14, 5, 7, 13, 15, 9, 16, 11, 10, 12]


if __name__ == "__main__":
    import contextlib
    import io
    import random

    def printed(func) -> str:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            func()
        return buf.getvalue()

    # ----- insertion example: 4, 2, 3, 5, 1, 6 -----
    small = BST()
    for v in [4, 2, 3, 5, 1, 6]:
        small.insert(v)
    assert small.root.data == 4
    assert small.root.left.data == 2 and small.root.left.right.data == 3
    assert small.root.left.left.data == 1
    assert small.root.right.data == 5 and small.root.right.right.data == 6

    small_r = BST()
    for v in [4, 2, 3, 5, 1, 6]:
        small_r.recursive_insert(v)
    assert small_r.preorder() == small.preorder() == [4, 2, 1, 3, 5, 6]

    # ----- traversals of the tree from the notes -----
    t = bst_from(NOTES_TREE)
    assert is_valid_bst(t.root)
    assert t.preorder() == [4, 2, 1, 3, 8, 6, 5, 7, 14, 13, 9, 11, 10, 12, 15, 16]
    assert t.inorder() == list(range(1, 17)) == t.inorder_iterative() == list(t)
    assert t.postorder() == [1, 3, 2, 5, 7, 6, 10, 12, 11, 9, 13, 16, 15, 14, 8, 4]
    assert t.breadth_first() == NOTES_TREE
    assert printed(t.breadth_first_print) == " ".join(map(str, NOTES_TREE)) + " \n"
    assert printed(t.inorder_print) == " ".join(map(str, range(1, 17))) + " \n"
    assert printed(t.pre_order_print).split() == list(map(str, t.preorder()))
    assert printed(t.post_order_print).split() == list(map(str, t.postorder()))

    # ----- search, height, depth -----
    for v in range(1, 17):
        assert t.search(v).data == v and t.search_recursive(v).data == v and v in t
    for v in (0, 17, 8.5):
        assert t.search(v) is None and t.search_recursive(v) is None and v not in t
    assert t.height() == t.height_iterative() == 7          # 4-8-14-13-9-11-10
    assert t.depth(4) == 0 and t.depth(8) == 1 and t.depth(10) == 6 and t.depth(99) == -1
    assert len(t) == 16 and t.min() == 1 and t.max() == 16

    # ----- removal example from the notes: remove 7, then 6, then 8 -----
    for remove_name in ("remove", "remove_recursive"):
        r = bst_from(NOTES_TREE)
        remove = getattr(r, remove_name)
        assert remove(7)                       # case 1: leaf
        assert r.search(6).right is None
        assert remove(6)                       # case 2: only a left child
        assert r.search(8).left.data == 5
        assert remove(8)                       # case 3: two children -> successor 9
        assert r.root.right.data == 9
        assert r.search(13).left.data == 11    # successor's parent adopts its right child
        assert r.preorder() == [4, 2, 1, 3, 9, 5, 14, 13, 11, 10, 12, 15, 16]
        assert is_valid_bst(r.root)
        assert not remove(100)                 # value not in tree
        # removing the root, including a root whose successor is its right child
        assert remove(4)
        assert r.root.data == 5 and is_valid_bst(r.root)
        assert remove(5)
        assert r.root.data == 9 and is_valid_bst(r.root)

    # successor is the direct right child of the removed node
    s = bst_from([10, 5, 20, 25])
    assert s.remove(10) and s.preorder() == [20, 5, 25]
    s = bst_from([10, 5, 20, 25])
    assert s.remove_recursive(10) and s.preorder() == [20, 5, 25]

    # ----- empty tree edge cases -----
    e = BST()
    assert e.search(1) is None and e.search_recursive(1) is None
    assert e.preorder() == e.inorder() == e.postorder() == e.breadth_first() == []
    assert e.height() == 0 == e.height_iterative() and len(e) == 0
    assert not e.remove(1) and not e.remove_recursive(1)
    assert printed(e.inorder_print) == "\n" and printed(e.breadth_first_print) == "\n"
    for f in (e.min, e.max):
        try:
            f()
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")
    one = bst_from([1])
    assert one.remove(1) and one.root is None
    one = bst_from([1])
    assert one.remove_recursive(1) and one.root is None

    # ----- duplicates go to the right -----
    d = bst_from([5, 5, 5])
    assert d.root.right.data == 5 and d.root.right.right.data == 5 and d.inorder() == [5, 5, 5]
    assert d.remove(5) and d.inorder() == [5, 5]

    # ----- copy is deep, clear empties the tree -----
    c = t.copy()
    assert c.preorder() == t.preorder() and c.root is not t.root
    c.remove(4)
    assert t.preorder()[0] == 4 and len(c) == 15
    c.clear()
    assert c.root is None and len(c) == 0 and len(t) == 16

    # ----- randomized test against a sorted list -----
    rng = random.Random(42)
    for _ in range(200):
        values = [rng.randint(0, 30) for _ in range(rng.randint(0, 40))]
        a, b = BST(), BST()
        for v in values:
            a.insert(v)
            b.recursive_insert(v)
        assert a.preorder() == b.preorder()
        expected = sorted(values)
        for v in rng.sample(range(0, 31), 15):
            in_list = v in expected
            assert a.remove(v) == in_list and b.remove_recursive(v) == in_list
            if in_list:
                expected.remove(v)
            assert a.inorder() == b.inorder() == expected
            assert is_valid_bst(a.root) and is_valid_bst(b.root)

    # ----- degenerate tree: recursion limit vs iterative code -----
    stick = BST()
    for v in range(5000):                       # sorted input -> a "linked list"
        stick.insert(v)                         # iterative insert has no depth limit
    assert stick.height_iterative() == 5000
    assert stick.search(4999).data == 4999
    try:
        stick.recursive_insert(5000)            # needs ~5000 nested calls
    except RecursionError:
        pass
    else:
        raise AssertionError("expected RecursionError with the default limit")

    print("preorder:     ", t.preorder())
    print("inorder:      ", t.inorder())
    print("postorder:    ", t.postorder())
    print("breadth first:", t.breadth_first())
    print("height:", t.height())
    print("All bst tests passed.")
