"""A minimal singly linked list (What are Linked Lists? page).

Builds the 5-node list from the page's diagram and shows why reaching the
k-th item takes k steps, while a Python list (an array) gets there in one.
"""

from __future__ import annotations

from typing import Any, Iterable


class Node:
    def __init__(self, data: Any, next: Node | None = None) -> None:
        self.data = data
        self.next = next


class SinglyLinkedList:
    def __init__(self, values: Iterable[Any] = ()) -> None:
        self.front: Node | None = None
        # build the chain back to front so each new node goes at the front
        for value in reversed(list(values)):
            self.front = Node(value, self.front)

    def get(self, index: int) -> Any:
        """Return the item at position index: follows index links, O(n)."""
        curr = self.front
        for _ in range(index):
            if curr is None:
                break
            curr = curr.next
        if curr is None or index < 0:
            raise IndexError("list index out of range")
        return curr.data

    def to_list(self) -> list[Any]:
        result = []
        curr = self.front
        while curr is not None:      # follow next links until we hit None
            result.append(curr.data)
            curr = curr.next
        return result


if __name__ == "__main__":
    numbers = [2.5, 1.3, 6.4, 3.6, 5.1]
    linked = SinglyLinkedList(numbers)

    assert linked.to_list() == numbers
    assert linked.get(4) == 5.1 == numbers[4]   # the 5th item
    assert linked.get(0) == 2.5
    assert linked.front.next.next.data == 6.4    # following links by hand
    assert linked.front.next.next.next.next.next is None

    for bad in (5, -1):
        try:
            linked.get(bad)
        except IndexError:
            pass
        else:
            raise AssertionError("expected IndexError")

    empty = SinglyLinkedList()
    assert empty.front is None and empty.to_list() == []
    try:
        empty.get(0)
    except IndexError:
        pass
    else:
        raise AssertionError("expected IndexError")

    print("All singly linked list tests passed.")
