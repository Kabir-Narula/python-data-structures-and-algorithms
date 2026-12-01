---
id: sentinels
title: "Modification - Sentinel Nodes"
sidebar_position: 27
description: "Use of sentinel nodes."
---

# Modification - Sentinel Nodes

Consider the push\_front()/pop\_front() example we did early. Both functions required us to check for a special case and essentially write 2 different versions of the same function for those special cases (inserting into an empty list, removing from a list with only one node). One modification we can make to our linked list in order to simplify the functions is to add the idea of sentinel nodes.

Sentinel nodes are nodes that exist at the front and back of a linked list. These nodes always exist from the time the linked list is created to the time it is destroyed. They do not hold any data. The purpose for their existence is to eliminate most of the special cases when writing functions.

Most of the special cases in our implementations involve checking whether the front/back pointers or next/prev pointers are None at the time or not. Sentinel nodes can help us dealing with these situations more easily by preventing these from happening, and let us have our code more simplified. In this section we will look at what it means to have sentinel nodes.

## Linked List Constructor - With Sentinels

The constructor of the linked list should set up an empty linked list. With sentinels, this effectively means we create two nodes whose data is undefined and point them at each other. One is the front sentinel the other the back sentinel. These nodes do not hold any data. Their purpose is to reduce special cases.

![](./images/sentinelempty.png)

Empty linked lists for linked lists with sentinels will have 2 nodes. The front sentinel and the back sentinel. These are created on list construction.

```python
class LinkedList:
    class Node:
        def __init__(self, data: Any, next: LinkedList.Node | None = None,
                     prev: LinkedList.Node | None = None) -> None:
            self.data = data
            self.next = next
            self.prev = prev

    def __init__(self) -> None:
        self.front = self.Node(None)
        self.back = self.Node(None, None, self.front)
        self.front.next = self.back
```

Here `None` is used as the sentinels' data because they do not hold any real data. Note that `front` and `back` now always refer to the sentinels, never to None.

### push\_front()

How will push\_front change with sentinels?

Step 1: Create new node, next node is the node that follows the front sentinel. The previous node is the front sentinel.

![](./images/sentinelpush1-py.png)

Step 2: Make the previous pointer of the node that follows the front sentinel point to the new node

![](./images/sentinelpush2-py.png)

Step 3: Set the next pointer of the front sentinel to the new node.

![](./images/sentinelpush3-py.png)

### Does the above always work?

In the non-sentinel version, we know that the function fails for empty linked lists. Does the above function work if you had an linked list that has sentinel nodes?

We begin with an empty linked list with sentinel nodes

Step 1: looks good so far

![](./images/sentinelpush4-py.png)

Step 2: No problem here

![](./images/sentinelpush5-py.png)

Step 3: and done... a valid linked list

![](./images/sentinelpush6-py.png)

As you can see from above, the same set of steps applied to the general case as well as empty list would end up with a proper linked list. Thus we only need one version of push\_front function (3 steps, no special case checks)

```python
def push_front(self, data: T) -> None:
    nn = self.Node(data, self.front.next, self.front)
    self.front.next.prev = nn
    self.front.next = nn
```

## pop\_front()

How will we change pop\_front() now that we have sentinels?

Step 1: Check to make sure list isn't empty. If it is do nothing. Otherwise continue to next steps. Remember that with sentinels, an empty list still has two nodes (the front and back sentinels). Our empty check is therefore going to look at whether those are the only nodes that exist. We can do this by checking if front sentinel's next pointer points to the back sentinel

Step 2: Make a local pointer point to the Node we want to remove. This will be the node that follows the front sentinel as it is the first node with real data. (hold this node so we don't lose it by accident)

![](./images/sentinelpop1.png)

Step 3: Make the front sentinel's next pointer point to second data node (the one that follows the one we want to remove)

![](./images/sentinelpop2-py.png)

:::caution Diagram label
The code caption in this diagram reads `self.front.next = nn`. For this step it should read `self.front.next = rm.next` (written as `rm.prev.next = rm.next` in the code below).
:::

Step 4: Make the previous pointer of the node that now follows the front sentinel point back to the front sentinel

![](./images/sentinelpop3-py.png)

Step 5: In C++ the node would now be deallocated. In Python nothing more is needed: once `rm` goes away, nothing refers to the removed node and the garbage collector frees it.

The code snippet to do this is:

```python
if self.front.next is not self.back:
    rm = self.front.next
    rm.next.prev = rm.prev
    rm.prev.next = rm.next
    del rm
```

:::info Added for the Python edition
The code writes steps 3 and 4 in terms of `rm`'s own links, and it does them in the opposite order. Since `rm.prev` is the front sentinel and `rm.next` is the second data node, `rm.prev.next = rm.next` is step 3 (`self.front.next = rm.next`) and `rm.next.prev = rm.prev` is step 4 (`self.front.next.prev = self.front`). The order does not matter here because neither line changes `rm.prev` or `rm.next`. The empty check uses `is not`, which compares object *identity*. That asks exactly the right question ("is this the very same node as the back sentinel?"), and it cannot be changed by a class defining `__eq__`, unlike `!=`.
:::

### Does the above always work?

When we looked at the linked list that did not use sentinels we saw that the general solution did not work when the node being removed was the only node left. Question is, will it work now if the node we want to remove is the only one left.

If we perform the four steps inside the if statement from the above snippet, this is what we will see:

Step 2:

![](./images/sentinelpop5-py.png)

Above looks fine.

Step 3:

![](./images/sentinelpop6-py.png)

This also looks correct

Step 4:

![](./images/sentinelpop7-py.png)

This was a problem in the non-sentinel version but we can see that there isn't a problem here. No access through None.

Thus, our function works for both the general and special case. Notice now, that our list is essentially an empty linked list (with just the two sentinels).

Putting all this together our pop\_front() function should look something like this:

```python
def pop_front(self) -> None:
    if self.front.next is not self.back:
        rm = self.front.next
        rm.next.prev = rm.prev
        rm.prev.next = rm.next
        del rm
```

## The rest of the sentinel list

:::info Added for the Python edition
push\_back, pop\_back, insert, erase and traversal for the sentinel version, showing how the sentinels remove every special case.
:::

The back end is the mirror image of the front end, and again there are no special cases:

```python
def push_back(self, data: T) -> None:
    nn = self.Node(data, self.back, self.back.prev)
    self.back.prev.next = nn
    self.back.prev = nn

def pop_back(self) -> None:
    if self.back.prev is not self.front:
        rm = self.back.prev
        rm.next.prev = rm.prev
        rm.prev.next = rm.next
        del rm
```

Notice that the two lines that unlink `rm` are *identical* in `pop_front` and `pop_back`. With sentinels, every real node always has a node before it and a node after it, so removing any node (front, back or middle) is the same two lines. Likewise, inserting before any node is the same three steps as `push_front`. That is exactly what `insert` and `erase` do (they take an iterator, see the [Implementation - Iterators](./implementation-iterators.md) page; `it._curr` is the node the iterator refers to):

```python
def insert(self, it: ConstIterator, data: T) -> Iterator:
    """Insert ``data`` just before ``it``. Same three steps as push_front."""
    after = it._curr
    nn = self.Node(data, after, after.prev)
    after.prev.next = nn
    after.prev = nn
    return self.Iterator(nn)

def erase(self, it: ConstIterator) -> Iterator:
    """Remove the item at ``it``; return an iterator to the item after it."""
    rm = it._curr
    if rm is self.back or rm is self.front:
        raise IndexError("cannot erase a sentinel")
    rm.next.prev = rm.prev
    rm.prev.next = rm.next
    following = rm.next
    rm.next = rm.prev = None
    return self.Iterator(following)
```

Compare these with the non-sentinel `insert`/`erase` in `code/E-Lists/doubly_linked_list.py`, which need separate branches for the first node, the last node and the end of the list.

Traversal starts at the node *after* the front sentinel and stops when it reaches the back sentinel (`PyIterator` is `typing.Iterator`, renamed on import because `Iterator` is the name of the nested iterator class):

```python
def __iter__(self) -> PyIterator[T]:
    curr = self.front.next
    while curr is not self.back:
        yield curr.data
        curr = curr.next
```

Usage:

```python
lst = LinkedList()
lst.push_back(2)
lst.push_front(1)
lst.push_back(3)
print(list(lst))      # [1, 2, 3]
lst.pop_front()
lst.pop_back()
lst.pop_back()
print(list(lst), lst.front.next is lst.back)   # [] True
```

### With or without sentinels?

| | Without sentinels | With sentinels |
|---|---|---|
| empty list | `front` and `back` are None | two sentinel nodes that point at each other |
| empty check | `self.front is None` | `self.front.next is self.back` |
| special cases | empty list, one-node list, first/last node | none |
| extra memory | none | two nodes per list |
| end() iterator | needs a reference to the list to step back | is simply the back sentinel |

The complete, tested sentinel version is in `code/E-Lists/sentinel_linked_list.py`. Its tests also run 2000 random push/pop operations on both versions and check they always agree.

### Practice questions

1. Write `__len__` for the sentinel list. Which node do you start counting from, and when do you stop?
2. Write `clear()` for the sentinel list. After it runs, what should `self.front.next` and `self.back.prev` be?
3. Some implementations use a *single* sentinel and make the list circular (the sentinel's `next` is the first node and its `prev` is the last). Rewrite `push_front`, `push_back` and `__iter__` for that design.
4. A sentinel's data is `None`. Why would `search(None)` be a bug if `search` started at `self.front` instead of `self.front.next`?
