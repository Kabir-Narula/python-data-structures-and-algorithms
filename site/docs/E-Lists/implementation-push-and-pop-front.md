---
id: implementation-push-and-pop-front
title: "push_front and pop_front"
sidebar_position: 26
description: "Implementation of push\\_front\\(\\), pop\\_front\\(\\)"
---

# push\_front and pop\_front

## Implementation - push\_front(), pop\_front()

This section of the notes walks through the implementation of push\_front() and pop\_front()

## push\_front(data)

The push\_front function adds a node to the front of the linked list. As with all insertion of nodes, the process can be generally described in the following manner:

1. create a new node with the appropriate data
2. link the new node up with the rest of the list

Let us start by considering how this would work in a general linked list. The steps are:

Step 1: Create new node, next node is the current front of list, there is no previous node which means that next node's prev should be set to None:

![](./images/pushfront1-py.png)

Step 2: Make the previous node of the current front of list point to the new node

![](./images/pushfront2-py.png)

Step 3: Make the front pointer point to the new node

![](./images/pushfront3-py.png)

Putting this together in code:

```python
nn = self.Node(data, self.front)
self.front.prev = nn
self.front = nn
```

### Does above always work?

Now lets consider if the following would work if we started off with a linked list that is empty.

Step 1:

![](./images/pushfront4-py.png)

Step one will run without problems

Step 2:

![](./images/pushfront5-py.png)

self.front is None, so self.front.prev will crash (Python raises `AttributeError: 'NoneType' object has no attribute 'prev'`). Thus, it looks like we need to skip this step or do something different if we have an empty list

Step 3:

![](./images/pushfront6-py.png)

The above will work. However, if we were to simply skip step 2, our linked list would not be valid as back would not be correctly set. The node we just added is not only the first node in the linked list but also the last. To make this work, we should add code to make back point to nn.

Putting all this together, The final function would look like the following:

```python
def push_front(self, data: T) -> None:
    nn = self.Node(data, self.front)
    if self.front is None:
        self.back = nn
    else:
        self.front.prev = nn
    self.front = nn
```

## pop\_front()

The pop\_front() function removes the first node from the linked list. The following are the general steps to remove a node:

1. check to make sure that the list isn't empty (or that the node to be removed actually exist).
2. unlink the node to be remove from the list (ensure other nodes are not lost in the process)
3. deallocate the memory for the node

:::tip Deallocation in Python
In Python we never deallocate memory ourselves. Once a node is unlinked and no variable or attribute refers to it any more, Python's garbage collector frees it automatically (see [Destructors and garbage collection](./implementation-list-and-nodes.md#destructors-and-garbage-collection)). So in Python, step 3 happens by itself once step 2 is done correctly.
:::

Given the above steps, let us consider how this would work in the general case. The steps for performing a pop\_front are:

Step 1: Check to make sure list isn't empty. If it is do nothing. Otherwise continue to next steps

Step 2: Make a local pointer point to the first node in the list (hold this node so we don't lose it by accident)

![](./images/popfront1-py.png)

Step 3: Make the front pointer point to the second node

![](./images/popfront2-py.png)

Step 4: Make the new front node's previous pointer None

![](./images/popfront3-py.png)

The code snippet to do this is:

```python
if self.front is not None:
    rm = self.front
    self.front = self.front.next
    self.front.prev = None
    del rm
```

:::tip
`del rm` does not delete the node. It only deletes the *name* `rm`, removing one reference to the node. The node itself is freed once nothing else refers to it. Because `rm` is a local variable that disappears when the function returns anyway, `del rm` is optional here; we keep it to mark where C++ code would `delete` the node.
:::

:::tip
A common misconception is that every variable that refers to a node needs a new node. Assigning a variable never creates an object: `rm = self.front` just makes `rm` refer to the node that already exists. Only calling `self.Node(...)` creates a new node. If you wrote `rm = self.Node(None)` and then `rm = self.front`, you would create a node for no reason, only for it to be thrown away. (In C++, where this misconception is about using `new`, the same mistake causes a memory leak.)
:::

### Does the above always work?

The snippet of code above works for the general linked list and empty linked lists. However, does it always work? Let us consider the following situation. If we only had one node left in the list, would the above snippet still work?

If we perform the four steps inside the if statement from the above snippet, this is what we will see:

Step 2:

![](./images/popfront5-py.png)

Above looks fine.

Step 3:

![](./images/popfront6-py.png)

This also looks correct

Step 4:

![](./images/popfront7-py.png)

If we were to try to do the above at this point we would end up crashing the program as front is currently None. This step will either need to be skipped for lists with just one node or something differnt will need to be done

The list is not in a valid state. We have a back pointer that still refers to the node we are removing, even though front says the list is empty. (In C++ the node would be deallocated, leaving back as an invalid, "dangling" pointer. In Python, back would keep the removed node alive.) For lists with just one node, we must also adjust the back pointer to None (as the list should get empty after removing its only node.)

Putting all this together our pop\_front() function should look something like this:

```python
def pop_front(self) -> None:
    if self.front is not None:
        rm = self.front
        self.front = self.front.next
        if self.front is None:
            self.back = None
        else:
            self.front.prev = None
        del rm
```

## push\_back() and pop\_back()

:::info Added for the Python edition
The mirror-image operations at the other end of the list, written with the same reasoning.
:::

Because our list keeps a reference to its last node, adding and removing at the back is also $O(1)$. The code is push\_front/pop\_front with `front` and `back` swapped and `next` and `prev` swapped. The same special cases appear: pushing into an empty list must also set `front`, and popping the only node must also set `front` to None.

```python
def push_back(self, data: T) -> None:
    nn = self.Node(data, None, self.back)
    if self.back is None:
        self.front = nn
    else:
        self.back.next = nn
    self.back = nn

def pop_back(self) -> None:
    if self.back is not None:
        rm = self.back
        self.back = self.back.prev
        if self.back is None:
            self.front = None
        else:
            self.back.next = None
        del rm
```

Usage:

```python
lst = LinkedList()
lst.push_front(2)
lst.push_front(1)
lst.push_back(3)
print(list(lst))   # [1, 2, 3]
lst.pop_front()
lst.pop_back()
print(list(lst))   # [2]
lst.pop_back()
print(lst.front, lst.back)   # None None
lst.pop_front()              # popping an empty list does nothing
```

(`list(lst)` works because the complete class has an `__iter__` method; see [Implementation - Iterators](./implementation-iterators.md).)

:::info Added for the Python edition
These notes follow the C++ standard library, where `pop_front()` removes an item but does not return it, and does nothing on an empty list. Python's own containers behave differently: `list.pop()` and `collections.deque.popleft()` *return* the removed item and raise `IndexError` if the container is empty. To match them, start `pop_front` with `if self.front is None: raise IndexError("pop from empty list")`, save `rm.data`, and `return` it at the end. The stack and queue classes on the [Stacks and Queues](./stacks-and-queues.md) page work that way.
:::

The tested code (`code/E-Lists/doubly_linked_list.py`) includes a `check_links` helper. It walks the list and asserts that every `next`/`prev` pair agrees and that `front` and `back` are correct. This is a good habit when writing linked structures: call it after every operation in your tests, especially on an empty list and a one-node list.

### Practice questions

1. Trace `push_front(1)`, `push_front(2)`, `pop_back()`, `pop_back()`, `pop_back()` on an empty list, drawing `front`, `back` and every node after each call.
2. Change `pop_front` so it returns the removed data and raises `IndexError` on an empty list.
3. What goes wrong (and when) if you forget the line `self.back = None` in `pop_front`? Write a test that would catch it.
4. Write `peek_front()` and `peek_back()` that return the first/last data without removing it.
