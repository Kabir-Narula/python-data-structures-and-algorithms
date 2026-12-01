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

Step 1: Create new node, next node is the current front of list, there is no previous node which means that next node's prev should be set to a nullptr:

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

self.front is None, so self.front.prev will crash. Thus, it looks like we need to skip this step or do something different if we have an empty list

Step 3:

![](./images/pushfront6-py.png)

The above will work. However, if we were to simply skip step 2, our linked list would not be valid as back would not be correctly set. The node we just added is not only the first node in the linked list but also the last. To make this work, we should add code to make back point to nn.

Putting all this together, The final function would look like the following:

```python
def push_front(self, data):
    nn = self.Node(data, self.front)
    if self.front is None:
        self.back = nn
    else:
        self.front.prev= nn
    self.front = nn
```

## pop\_front()

The pop\_front() function removes the first node from the linked list. The following are the general steps to remove a node:

1. check to make sure that the list isn't empty (or that the node to be removed actually exist).
2. unlink the node to be remove from the list (ensure other nodes are not lost in the process)
3. deallocate the memory for the node

Given the above steps, let us consider how this would work in the general case. The steps for performing a pop\_front are:

Step 1: Check to make sure list isn't empty. If it is do nothing. Otherwise continue to next steps

Step 2: Make a local pointer point to the first node in the list (hold this node so we don't lose it by accident)

![](./images/popfront1-py.png)

Step 3: Make the front pointer point to the second node

![](./images/popfront2-py.png)

Step 4: Make the new front node's previous pointer a nullptr

![](./images/popfront3-py.png)

The code snippet to do this is:

```python
if self.front is not None:
    rm = self.front
    self.front = self.front.next
    self.front.prev = None
    del rm
```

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

If we were to try to do the above at this point we would end up crashing the program as front is currently nullptr. This step will either need to be skipped for lists with just one node or something differnt will need to be done

The list is not in a valid state. We have a back pointer that points to the memory location of the node that should be deallocated. This pointer is therefore invalid. For lists with just one node, we must also adjust the back pointer to a nullptr/None (as the list should get empty after removing its only node.)

Putting all this together our pop\_front() function should look something like this:

```python
def pop_front(self):
    if self.front is not None:
        rm = self.front
        self.front = self.front.next
        if self.front is None:
            self.back = None
        else:
            self.front.prev = None
        del rm
```
