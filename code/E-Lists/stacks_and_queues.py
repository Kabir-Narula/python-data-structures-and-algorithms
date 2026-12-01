"""Stacks and queues (Stacks and Queues page).

Covers:
- ArrayStack: array + "end of array" tracker, grows by doubling,
- LinkedStack: singly linked list, push and pop at the front,
- LinkedQueue: singly linked list with a back reference, enqueue at the back
  and dequeue at the front,
- CircularQueue: array treated as a ring, front index + count,
- collections.deque as Python's ready-made stack/queue,
- two applications: bracket checking and postfix evaluation (both stacks).
"""

from __future__ import annotations

from collections import deque
from typing import Any, Generic, TypeVar

T = TypeVar("T")


class ArrayStack(Generic[T]):
    """Stack stored in an array. The top is the last used slot."""

    def __init__(self, capacity: int = 4) -> None:
        self._data: list[Any] = [None] * capacity
        self._size = 0                       # index of the next free slot

    def push(self, value: T) -> None:
        if self._size == len(self._data):    # full: double the array
            self._data = self._data + [None] * len(self._data)
        self._data[self._size] = value
        self._size += 1

    def pop(self) -> T:
        if self._size == 0:
            raise IndexError("pop from empty stack")
        self._size -= 1
        value = self._data[self._size]
        self._data[self._size] = None        # let the item be garbage collected
        return value

    def top(self) -> T:
        if self._size == 0:
            raise IndexError("top of empty stack")
        return self._data[self._size - 1]

    def is_empty(self) -> bool:
        return self._size == 0

    def __len__(self) -> int:
        return self._size


class LinkedStack(Generic[T]):
    """Stack stored in a singly linked list. The top is the first node."""

    class Node:
        def __init__(self, data: Any, next: LinkedStack.Node | None = None) -> None:
            self.data = data
            self.next = next

    def __init__(self) -> None:
        self._top: LinkedStack.Node | None = None
        self._size = 0

    def push(self, value: T) -> None:
        self._top = self.Node(value, self._top)          # O(1) insert at front
        self._size += 1

    def pop(self) -> T:
        if self._top is None:
            raise IndexError("pop from empty stack")
        value = self._top.data
        self._top = self._top.next                       # O(1) remove at front
        self._size -= 1
        return value

    def top(self) -> T:
        if self._top is None:
            raise IndexError("top of empty stack")
        return self._top.data

    def is_empty(self) -> bool:
        return self._top is None

    def __len__(self) -> int:
        return self._size


class LinkedQueue(Generic[T]):
    """Queue stored in a singly linked list that also tracks its last node.

    enqueue adds at the back (O(1) thanks to the back reference) and dequeue
    removes from the front (O(1)), so the oldest item is always at the front.
    """

    class Node:
        def __init__(self, data: Any, next: LinkedQueue.Node | None = None) -> None:
            self.data = data
            self.next = next

    def __init__(self) -> None:
        self._front: LinkedQueue.Node | None = None
        self._back: LinkedQueue.Node | None = None
        self._size = 0

    def enqueue(self, value: T) -> None:
        nn = self.Node(value)
        if self._back is None:          # empty queue: new node is front AND back
            self._front = nn
        else:
            self._back.next = nn
        self._back = nn
        self._size += 1

    def dequeue(self) -> T:
        if self._front is None:
            raise IndexError("dequeue from empty queue")
        value = self._front.data
        self._front = self._front.next
        if self._front is None:         # removed the only node
            self._back = None
        self._size -= 1
        return value

    def front(self) -> T:
        if self._front is None:
            raise IndexError("front of empty queue")
        return self._front.data

    def is_empty(self) -> bool:
        return self._front is None

    def __len__(self) -> int:
        return self._size


class CircularQueue(Generic[T]):
    """Queue stored in an array used as a ring.

    We track the index of the front item and the number of items. The back
    index is (front + count) % capacity. Storing a count instead of a second
    index avoids the classic ambiguity where front == back could mean either
    "empty" or "full".
    """

    def __init__(self, capacity: int = 4, can_grow: bool = True) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._data: list[Any] = [None] * capacity
        self._front = 0
        self._count = 0
        self._can_grow = can_grow

    def is_full(self) -> bool:
        return self._count == len(self._data)

    def is_empty(self) -> bool:
        return self._count == 0

    def __len__(self) -> int:
        return self._count

    def _grow(self) -> None:
        """Copy the items, oldest first, into an array twice the size."""
        old = self._data
        self._data = [None] * (2 * len(old))
        for i in range(self._count):
            self._data[i] = old[(self._front + i) % len(old)]
        self._front = 0

    def enqueue(self, value: T) -> None:
        if self.is_full():
            if not self._can_grow:
                raise OverflowError("enqueue on full queue")
            self._grow()
        back = (self._front + self._count) % len(self._data)   # wrap around
        self._data[back] = value
        self._count += 1

    def dequeue(self) -> T:
        if self._count == 0:
            raise IndexError("dequeue from empty queue")
        value = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)      # wrap around
        self._count -= 1
        return value

    def front(self) -> T:
        if self._count == 0:
            raise IndexError("front of empty queue")
        return self._data[self._front]


def brackets_balanced(text: str) -> bool:
    """Return True if every (, [ and { in text is closed in the right order."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []               # a Python list is a perfectly good stack
    for ch in text:
        if ch in "([{":
            stack.append(ch)            # push
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack                    # anything left open is unbalanced


def evaluate_postfix(expression: str) -> float:
    """Evaluate a space-separated postfix expression such as '3 4 + 2 *'."""
    ops = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
    }
    stack: list[float] = []
    for token in expression.split():
        if token in ops:
            if len(stack) < 2:
                raise ValueError("not enough operands")
            right = stack.pop()         # the right operand was pushed last
            left = stack.pop()
            stack.append(ops[token](left, right))
        else:
            stack.append(float(token))
    if len(stack) != 1:
        raise ValueError("malformed expression")
    return stack[0]


def check_stack(stack: Any) -> None:
    assert stack.is_empty() and len(stack) == 0
    for x in range(10):
        stack.push(x)
    assert stack.top() == 9 and len(stack) == 10
    assert [stack.pop() for _ in range(10)] == list(range(9, -1, -1))   # newest first
    assert stack.is_empty()
    for method in (stack.pop, stack.top):
        try:
            method()
        except IndexError:
            pass
        else:
            raise AssertionError("expected IndexError on empty stack")
    stack.push("a"); stack.push("b")
    assert stack.pop() == "b"
    stack.push("c")
    assert stack.pop() == "c" and stack.pop() == "a"


def check_queue(queue: Any) -> None:
    assert queue.is_empty() and len(queue) == 0
    for x in range(10):
        queue.enqueue(x)
    assert queue.front() == 0 and len(queue) == 10
    assert [queue.dequeue() for _ in range(10)] == list(range(10))      # oldest first
    assert queue.is_empty()
    for method in (queue.dequeue, queue.front):
        try:
            method()
        except IndexError:
            pass
        else:
            raise AssertionError("expected IndexError on empty queue")
    # interleave operations so the ring wraps around many times
    expected = deque()
    n = 0
    for step in range(500):
        if step % 3 == 2:
            assert queue.dequeue() == expected.popleft()
        else:
            queue.enqueue(n); expected.append(n); n += 1
        assert len(queue) == len(expected)
        if expected:
            assert queue.front() == expected[0]


if __name__ == "__main__":
    check_stack(ArrayStack(capacity=1))
    check_stack(LinkedStack())
    check_queue(LinkedQueue())
    check_queue(CircularQueue(capacity=1))
    check_queue(CircularQueue(capacity=8))

    # a fixed-size ring buffer reports when it is full
    q = CircularQueue(capacity=3, can_grow=False)
    for x in "abc":
        q.enqueue(x)
    assert q.is_full()
    try:
        q.enqueue("d")
    except OverflowError:
        pass
    else:
        raise AssertionError("expected OverflowError")
    assert q.dequeue() == "a"
    q.enqueue("d")                       # reuses the slot at index 0
    assert [q.dequeue() for _ in range(3)] == ["b", "c", "d"]

    # Python's built-in options
    stack = []
    stack.append(1); stack.append(2)
    assert stack[-1] == 2 and stack.pop() == 2

    queue = deque()
    queue.append("first"); queue.append("second")
    assert queue[0] == "first"
    assert queue.popleft() == "first" and queue.popleft() == "second"
    try:
        queue.popleft()
    except IndexError:
        pass
    else:
        raise AssertionError("expected IndexError")

    # applications
    assert brackets_balanced("")
    assert brackets_balanced("a[i] = (b + c) * {d}")
    assert brackets_balanced("([]{()})")
    assert not brackets_balanced("(]")
    assert not brackets_balanced("((")
    assert not brackets_balanced(")(")
    assert not brackets_balanced("([)]")

    assert evaluate_postfix("3 4 + 2 *") == 14
    assert evaluate_postfix("5 1 2 + 4 * + 3 -") == 14
    assert evaluate_postfix("10 4 /") == 2.5
    assert evaluate_postfix("7") == 7
    for bad in ("1 +", "1 2", ""):
        try:
            evaluate_postfix(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad!r}")

    print("All stack and queue tests passed.")
