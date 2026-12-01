"""Generic (type-hinted) declaration of the BST class from the
"BST Implementation" page. Type hints change nothing at run time; they only
document what the tree stores and let tools such as mypy check usage.
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class BST(Generic[T]):
    class Node(Generic[T]):
        def __init__(self, data: T, left: Optional[BST.Node[T]] = None,
                     right: Optional[BST.Node[T]] = None) -> None:
            self.data = data
            self.left = left
            self.right = right

    def __init__(self) -> None:
        self.root: Optional[BST.Node[T]] = None


numbers: BST[int] = BST()
words: BST[str] = BST()


if __name__ == "__main__":
    # a new tree is empty
    assert numbers.root is None and words.root is None

    # nodes can be linked by hand to form a small tree:   5
    #                                                     / \
    #                                                    3   8
    numbers.root = BST.Node(5, BST.Node(3), BST.Node(8))
    assert numbers.root.data == 5
    assert numbers.root.left is not None and numbers.root.left.data == 3
    assert numbers.root.right is not None and numbers.root.right.data == 8
    assert numbers.root.left.left is None and numbers.root.left.right is None

    # the hints are not enforced at run time (duck typing still applies)
    words.root = BST.Node("pear")
    assert words.root.data == "pear"

    # values that can't be compared raise TypeError when compared
    try:
        _ = 3 < "three"  # type: ignore[operator]
    except TypeError:
        pass
    else:
        raise AssertionError("expected TypeError")

    print("All bst_typed_declaration tests passed.")
