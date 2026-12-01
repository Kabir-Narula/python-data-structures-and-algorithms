---
id: stacks-and-queues
title: "Stacks and Queues"
sidebar_position: 28
description: "Stacks and Queues"
---

# Stacks and Queues

A ***stack*** is a kind of list where items are always added to the front and removed from the front. Thus, a stack is a ***First In, Last Out*** (FILO) structure. A stack can be thought of a structure that resembles a stack of trays. Each time a new piece of data is added to the stack, it is placed on the top. Each time a piece of data is removed it also must be removed from the top. Typically only the top item is visible. You cannot remove something from the middle.

***Queues*** like stacks are a special kind of list. In the case of a queue, items are added to the back and removed from the front. In other words a queue is a First In First Out (FIFO) structure. A queue is essentially a line up.

:::caution

The idea of ***front,*** ***back***, and ***top*** in stacks and queues have absolutely nothing to do with their positions within the data structures used to implement them. It is up to the implementer to make that decision on where to put the frontmost, topmost and backmost items and maintain order.

:::

## Operations

Typically stacks and queues have the ability to do the following:

- add an item
- remove an item
- access the "next" item to be removed

There are various names that we attribute to these operations for these:

| **Operation** | **Stack** | **Queue** |
|---|---|---|
| add an item | push | enqueue |
| remove an item | pop | dequeue |
| access the "next" item to be removed | top | front |

The most important thing to remember about stacks and queues is that its all about the ordering. This absolutely must be tracked and maintained. When you add an item it must be positioned as the newest item. When you remove an item the one you remove is always the newest item for stacks or the oldest item for queues. You can't put something into the middle of a stack or queue. When you remove there is only one item that you can remove. Access is typically only granted to the item that is at the top/front of the stack/queue.

:::info

Stacks and Queues are NOT for general storage. They are used to track ordering. Any other features other than the 3 above must be secondary.

:::

## Applications

Applications of stacks and queues typically involve tracking the ordering of a set of values. The question is whether the application is interested in the data in the same order as it was received or reverse. Note that this is not as straight forward as it may seem. We are not talking about encountering all the data in one go. It will typically involve continuous adding and removing of data to the Stack or Queue.

Some examples:

- bracket checking (stack)
- breadthfirst tree traversals (queue)
- infix to postfix expression (stack)
- postfix expression calculation (stack)

## Stack Implementation

There are two general ways to implement a stack. As a stack is essentially a list with a restriction on the operations of a list, we can use either an array or a linked list to implement a stack. The key to understanding how to do this efficiently is to understand the nature of a stack.

A stack is a FILO (first in last out) structure. Thus, the most important thing to remember about it is that when you remove an item from the stack, you want to remove the newest item, where ever that may be. How it is stored internally (which end of the list do you insert into for example) does not matter as long as you always remove the newest item. Thus, the question of how to implement a stack comes down to choosing an algorithm such that the operations can be completed as quickly as possible.

Recall that the operations are as follows:

- **push** - add a new item to the stack
- **pop** - removes top item from the stack
- **initialize** - create an empty stack
- **isEmpty** - tests for whether or not stack is empty
- **isFull** - tests to see if stack is full and cannot grow (not always needed)
- **top** - looks at value of the top item but do not remove it

### Array Implementation

With a list that implemented as an array we typically start by creating an array that is bigger than what we need. To add a value to the end of an array is a constant time operation as long as we track where the end is. If we were to do that, the most recently added item will be at the back of the array. Removing that item simply involves decreasing the end of array tracker by one.

Check out this animation for details:

[http://cathyatseneca.github.io/DSAnim/web/arraystack.html](http://cathyatseneca.github.io/DSAnim/web/arraystack.html)

#### Python: array-based stack

:::info Added for the Python edition
A Python version of the array stack described above.
:::

`_size` is the "end of array" tracker: it is the index of the next free slot, so the top item is at `_size - 1`. When the array is full we double it, so this stack never needs an `is_full` check.

```python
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
```

In everyday Python you don't need this class: a built-in `list` already *is* an array-based stack. `append` pushes, `pop()` pops and `[-1]` reads the top, all in $O(1)$ (amortised for `append`).

```python
stack = []
stack.append(1)    # push
stack.append(2)
print(stack[-1])   # 2  (top)
print(stack.pop()) # 2  (pop)
```

### Linked List Implementation

To implement a stack using a linked list, we have to consider the type of linked list we would use and which end of the list we would want to insert to.

The simplest linked list is a singly list. If this linked list was implemented with just a pointer to the first node, insertion would be O(1) at front of list, O(n) at back of list. removal is O(1) at front of list and O(n) at back of list. If we added an end pointer to the list, then insertion to back of list can be O(1) also, however removing from the back of the list will still be O(n).

If we were to insert always at front of list, then the most recently added item would be at the front of the list. Thus, removal must occur from the front as we always remove the most recently added item. Since we can do both quickly with a simple singularly linked list, that is all we will need to do.

Check out this animation for details:

[http://cathyatseneca.github.io/DSAnim/web/llstack.html](http://cathyatseneca.github.io/DSAnim/web/llstack.html)

#### Python: linked list stack

:::info Added for the Python edition
A Python version of the singly linked list stack described above.
:::

The top of the stack is the first node. `push` puts a new node in front of it and `pop` removes it, both $O(1)$. A size counter makes `len()` $O(1)$ too.

```python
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
```

Usage (both stack classes behave the same way):

```python
s = LinkedStack()
for x in [1, 2, 3]:
    s.push(x)
print(s.top(), len(s))   # 3 3
print(s.pop(), s.pop())  # 3 2   (newest first)
print(s.is_empty())      # False
```

## Queue Implementation

This section will look at how to efficiently implement a queue using both an array and a linked list. Like a stack, a queue is also a special type of list. While a queue is a "line up" the ideas of front and back are not meant to be taken literally. The key is to understand that a Queue is a FIFO (first in first out) structure. That is the item to be removed is the oldest item in the list. as long as this is true, it doesn't matter where exactly the items get put into the queue or where it is removed.

### Linked List implementation

To implement a queue using a linked list, we have to consider the type of linked list we would use and which end of the list we would want to insert to.

The simplest linked list is a singly list. If this linked list was implemented with just a pointer to the first node, insertion would be O(1) at front of list, O(n) at back of list. removal is O(1) at front of list and O(n) at back of list. If we added an end pointer to the list, then insertion to back of list can be O(1) also, however removing from the back of the list will still be O(n).

Now, if we perform enqueue by inserting at the front of the list, the oldest item would be at the back of the list and thus, dequeue would have to be done there. enqueue would be quick O(1) but dequeue would be slow O(n). However, if we enqueue by inserting to the end of the list using a linked list that tracks the last node, then the oldest item would be at the front of the linked list. This will allow us to perform enqueue and dequeue in O(1) time.

Checkout this animation for details:

[http://cathyatseneca.github.io/DSAnim/web/llqueue.html](http://cathyatseneca.github.io/DSAnim/web/llqueue.html)

#### Python: linked list queue

:::info Added for the Python edition
A Python version of the linked list queue described above.
:::

The oldest item is at the front node and the newest at the back node. Note the two special cases familiar from the linked list pages: enqueueing into an empty queue must set `_front` as well, and dequeueing the last item must reset `_back` to None.

```python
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
```

### Array Implementation

Implementing a queue with an array is a bit more complicated than implementing a stack using an array.

Consider the typical way we implement a list using an array. To insert a value to the front of the list, we would move all existing values to an element that is one index higher in the array then add the new value to the first element. To remove a value we would move all values in the array to element one index lower, overwriting the first element. Both the removal and insertion are O(n) operations.

Thus, if we were to use this list, and performed enqueues at the front of the list, the enqueue function would be O(n). Enqueuing in this manner would mean that the oldest item would be at the back of the array. Removing from back of list is fast so we can accomplish this in O(1) time as long as we track where the last item is.

Now... if we were to enqueue to the end of the list, the oldest item would be at the front, and thus removal would have to be done to the front of the list. In this case, enqueue would be fast O(1) but dequeue would be slow O(n).

So clearly we need to come up with a better way to handle this.

One way that we can handle this is to track two indices instead of one. The first is the index of the element at the front of the list. The second is the index of the element at the back of the list. When you insert, insert to the index of the back element and increment the index for back. When you remove, remove by incrementing the index of the front. The second part of the implementation is that we need to treat the array as if it is a ring. That is, the next element of the last element is the first element and the previous element of the first element is the last element. If we do not, we will quickly create a list with lots of unused space at the front of the list and run out of space.

Check out this animation for details:

[http://cathyatseneca.github.io/DSAnim/web/arrayqueue.html](http://cathyatseneca.github.io/DSAnim/web/arrayqueue.html)

#### Python: circular array queue

:::info Added for the Python edition
A Python version of the ring-shaped array queue described above.
:::

The `%` (modulo) operator makes the indices wrap around: with a capacity of 8, the slot after index 7 is `(7 + 1) % 8 == 0`. Instead of a separate back index, this version stores the *number* of items. The back slot is then `(front + count) % capacity`. If you store two indices, `front == back` could mean either "empty" or "full", so you must keep a count or leave one slot unused to tell them apart. When the ring is full it can either refuse the new item (a fixed-size *ring buffer*) or grow by copying the items, oldest first, into an array twice the size.

```python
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
```

Usage:

```python
q = CircularQueue(capacity=3, can_grow=False)
for x in "abc":
    q.enqueue(x)
print(q.is_full())     # True
print(q.dequeue())     # a
q.enqueue("d")         # goes into slot 0, freed by the dequeue
print([q.dequeue() for _ in range(3)])   # ['b', 'c', 'd']   (oldest first)
```

## Stacks and queues in Python's standard library

:::info Added for the Python edition
Which ready-made Python tools to use for stacks and queues, and one common trap.
:::

- **Stack:** use a `list`. `append(x)`, `pop()` and `stack[-1]` are all $O(1)$.
- **Queue:** use `collections.deque`. `append(x)` adds at the back, `popleft()` removes from the front and `queue[0]` reads the front, all $O(1)$. A `deque` also works as a stack (`append`/`pop`) and supports `appendleft` for adding at the front.
- **Do not** use a `list` as a queue with `pop(0)` or `insert(0, x)`. Those are $O(n)$ because every other item shifts, exactly the problem described in the array queue section above. A loop that dequeues $n$ items this way takes $O(n^2)$ time.
- `queue.Queue` (and `queue.LifoQueue` for stacks) are thread-safe versions for passing work between threads. They are slower, and you only need them in multi-threaded programs.
- `heapq` and `queue.PriorityQueue` are *priority queues*: they remove the smallest item first rather than the oldest. These are covered in a later chapter.

```python
from collections import deque

queue = deque()
queue.append("first")      # enqueue
queue.append("second")
print(queue[0])            # first   (front)
print(queue.popleft())     # first   (dequeue)
print(queue.popleft())     # second
# queue.popleft() now raises IndexError: pop from an empty deque
```

### Summary of run times

| Implementation | push / enqueue | pop / dequeue | top / front |
|---|---|---|---|
| `ArrayStack` / Python `list` as a stack | $O(1)$ amortised | $O(1)$ | $O(1)$ |
| `LinkedStack` | $O(1)$ | $O(1)$ | $O(1)$ |
| `LinkedQueue` | $O(1)$ | $O(1)$ | $O(1)$ |
| `CircularQueue` | $O(1)$ amortised | $O(1)$ | $O(1)$ |
| `collections.deque` (either use) | $O(1)$ | $O(1)$ | $O(1)$ |
| Python `list` as a queue with `pop(0)` | $O(1)$ amortised | $O(n)$ | $O(1)$ |

## Applications in Python

:::info Added for the Python edition
Two of the stack applications listed above, written in Python.
:::

**Bracket checking.** Push every opening bracket. For every closing bracket, the most recent unmatched opening bracket (the top of the stack) must be the matching kind. At the end, the stack must be empty.

```python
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


print(brackets_balanced("a[i] = (b + c) * {d}"))   # True
print(brackets_balanced("([)]"))                   # False
print(brackets_balanced("(("))                     # False
```

**Postfix expression calculation.** In postfix (reverse Polish) notation the operator comes after its operands: `3 4 + 2 *` means $(3 + 4) \times 2$. Push numbers. When you see an operator, pop two operands, apply the operator and push the result.

```python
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


print(evaluate_postfix("3 4 + 2 *"))           # 14.0
print(evaluate_postfix("5 1 2 + 4 * + 3 -"))   # 14.0
```

The complete, tested code for every class and function on this page is in `code/E-Lists/stacks_and_queues.py`.

### Practice questions

1. Trace `brackets_balanced("{[()]}(")` and show the stack after each character.
2. Implement a queue using two stacks (two Python lists) so that each operation is $O(1)$ amortised. (Hint: push onto an "in" stack; when the "out" stack is empty, move everything across.)
3. In `CircularQueue`, why must `_grow` copy the items starting at `_front` rather than simply copying `self._data` slot by slot?
4. Write a function that uses a `deque` to print the last `k` lines of a file, holding at most `k` lines in memory. (Hint: look at `deque(maxlen=k)`.)
5. Which structure (stack or queue) would you use to undo the last edit in a text editor? To serve print jobs in the order they arrive?
