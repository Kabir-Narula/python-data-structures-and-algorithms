---
id: intro-to-linked-lists
title: "What are Linked Lists?"
sidebar_position: 22
description: "An introduction to Linked-Lists"
---

# What are Linked Lists?

This section provides you with a high level introduction to the linked list data structure.

If you have ever used a list from the C++ STL, that is implemented as a linked list... so while you may not have actually implemented it, you might have used it. However there are definitely some important issues to consider when using a linked list. This section will provide a brief introduction to linked list and its concepts. Note that Python list is not linked list based.

## Introduction

A linked list is a data structure that stores a collection of data objects in a sequential manner. Each data object in list is stored in a **node**. Each node consists of a single data object along with at least one pointer to another node, typically the next node within the list. The linked list object itself must contain a pointer to a node within the list that will allow access to every other node by following the pointers in the node. Usually this is a pointer to the first node in the linked list.

If you wanted to store an array of 5 numbers in an array this is what the array would look like:

![array of 5 floats](./images/inline-34dcad16d4.png)

A simple linked list that stores the same 5 numbers in the same sequence would look like this

![](./images/basicslist.png)

The above is a ***singly linked list***. It is called this because there is a single pointer out of each node to another node.

:::info Added for the Python edition
The diagrams in these notes label the fields `front_`, `data_` and `next_`. The trailing underscore is a C++ naming habit for data members. In the Python code we simply call them `front`, `data` and `next`. Python has no pointers either: a variable or attribute holds a *reference* to an object, which plays exactly the same role as the arrows in the diagrams. `None` (drawn as a slashed zero) means "refers to nothing".
:::

:::caution

Note that while the above diagram only has a single pointer out of the linked list object itself, it is not part of the definition of a singly linked list. The single link only refers to the link from one node to another, the fact there is only one link to the set of nodes.

:::

Due to the way they are implemented, it is very fast to reach the first node in the linked list. However, to get to any other node, we must iterate through the list from node to node. Thus to get to the 5th node, we have to start at the first and follow the next pointers until we reach the 5th one.

This is different from an array. When you have an array, if you wanted to access the 5th item in the array, you would simply access array\[4\] which can be done in constant time because under that array is a mathematical calculation that is not affected by the array size.

## Typical Operations

To look at how to implement a linked list, the operations a linked list can do should be considered. A linked list can typically support some subset of the following operations.

- push\_front - add an item to the front of the linked list
- push\_back - add an item to the back of the linked list
- pop\_front - remove the frontmost item from the linked list
- pop\_back - remove the backmost item from the linked list
- insert - given a point within the list insert an item just before that point
- erase - remove a node at a specific point within the list
- erase(a,b) - erases all nodes between a and b
- traversals - some operation that applies to every node in the list

## Enhancements

To support the above operations, a linked list typically will store more information than the basic list. We will detail these in the implementation section

## A first linked list in Python

:::info Added for the Python edition
A tiny singly linked list that builds the list from the diagram above and shows why reaching the 5th item takes several steps.
:::

Each node is an object with a `data` attribute and a `next` attribute that refers to the following node (or `None` for the last node). The list object only needs to remember the front node.

```python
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
```

Usage:

```python
numbers = [2.5, 1.3, 6.4, 3.6, 5.1]
linked = SinglyLinkedList(numbers)

print(linked.to_list())               # [2.5, 1.3, 6.4, 3.6, 5.1]
print(linked.get(4), numbers[4])      # 5.1 5.1
print(linked.front.next.next.data)    # 6.4  (following links by hand)
```

`numbers[4]` is a single address calculation. `linked.get(4)` has to follow four `next` references first, and in general `get(k)` takes $O(k)$ steps.

:::tip Python's built-in containers
Python's `list` is an array, not a linked list. The closest built-in relative of a linked list is `collections.deque`. In CPython it is a doubly linked list of fixed-size *blocks* of items, which gives $O(1)$ adds and removes at both ends but $O(n)$ access in the middle. You rarely need to write your own linked list in everyday Python, but building one is the best way to understand references, and the same node-and-link ideas come back in trees and graphs.
:::

The complete, tested code is in `code/E-Lists/singly_linked_list.py`.

### Practice questions

1. Write a method `push_front(self, data)` for `SinglyLinkedList` that adds a new node at the front in $O(1)$ time.
2. Write a method `__len__` that counts the nodes. What is its run time? How could you make it $O(1)$?
3. Why can't binary search be done efficiently on a linked list, even when the values are sorted?
4. Write a method that reverses the list *in place* (by changing `next` references, without creating new nodes).
