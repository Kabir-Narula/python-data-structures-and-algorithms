---
id: heap-sort
title: "Heapify and Heap Sort"
sidebar_position: 43
description: "heapsort"
---

# Heapify and Heap Sort

Recall that Heap Sort basically operates by building a heap with *n* values then destroying the heap.

A complete binary tree with n nodes means that at most there are log n nodes from the root (top) to a leaf (a node at the bottom of the tree)

Insertion may require the percolate up process. The number of times a node needs to percolate up can be no more than the number of nodes from the root to the leaf. Therefore, it is pretty easy to see that this percolate up process is O(log n) for a tree with n nodes. This means that to add a value to a Heap is a process that is O(log n). In order for us to build a heap we need to insert into it n times. Therefore, the worst case runtime for this process is O(n log n)

The deletion process may require a percolate down process. Like the percolate up process this also is O(log n). Thus, to remove a value from the heap is O(log n). We need to remove n values so this process is O(n log n).

To heap sort we build heap O(n log n) then destroy the heap O(n log n). Therefore the whole sorting algorithm has a runtime of O(n log n)

Our heap can be represented with an array. The simplest implementation of heap sort would be to create a heap object:

:::caution

A simple but not good implementation of heap sort

```python

def heap_sort(mylist):
    the_heap = Heap()     # we assume we have created some Heap Object
    size = len(mylist)
    for i in range(0, size):
        the_heap.insert(mylist[i])

    for i in range(0, size):
        mylist[i] = the_heap.front()
        the_heap.delete()
```

(With the `MinHeap` class from the [previous page](./binary-heaps.md) in place of `Heap`, this function does sort the list in ascending order; it is just wasteful.)

:::

but this is not actually a good implementation. The above would create a heap as it goes meaning that we need to actually double the data storage as the heap itself would be an array that is as big as data. Thus, the function would have the same drawback as merge sort. Furthermore building a heap by multiple insertions is actually slower than making a heap in place. Thus, instead of building an actual heap with a heap object, we will implement heap sort by turning the array into a heap in place then removing from it in place.

One way we can do this by borrowing the idea from insertion sort... in that algorithm we start off by hiving off the first element and saying that it is a sorted array. We then "insert" successive elements into this sorted array so that it stays sorted.

Remember that a heap uses every element of the array without any sort of gaps. If you have a heap with n elements, you need n element array to represent the heap. If you took a value out, then the array size decreases by 1. After doing a removal, you effectively end up with an open spot at the back of the array. Thus, we sort by filling those open spots with the value being removed, forming a sorted list as the values being removed will come out based on their priority ordering.

Thus heap sort works like this:

1. we build a heap in place (turn the array of unsorted numbers into a heap)
2. we remove a value from the heap and place that value at the end of the array.

One key thing we have to change though is the priority. We actually need to ensure that items that should go towards the end of the array is considered highest priority for the heap. Thus if we were sorting an array in ascending order (small to big) we should give larger values a higher priority.

## Heapify

Since our heap is actually implemented with an array, it would be good to have a way to actually create a heap in place starting with an array that isn't a heap and ending with an array that is heap. While it is possible to simply "insert" values into the heap repeatedly, the faster way to perform this task is an algorithm called Heapify.

In the Heapify Algorithm, works like this:

Given a node within the heap where both its left and right children are proper heaps (maintains proper heap order) , do the following:

- If the node has higher priority than both children, we are done, the entire heap is a proper heap
- Otherwise
  
  - swap current node with higher priority child
  - heapify() that subtree

Effectively what is happening is that we already know that both the left and right children are proper heaps. If the current node is higher priority than both children then the entire heap must be proper

However if its not then we do a swap, this means that the current node's value has now gone down into one of the subtrees. This could cause that subtree to no longer be a heap because the root of that subtree now has a value of lower priority than it use to have. so we heapify the subtree.

### Building a maxheap in place

This example will start with an array that is not heap. It will perform heapify() on it to form a max heap (bigger values have higher priority). In each of the diagrams below, the argument to heapify() is the index corresponding to the node

![](./images/heapify1.png)

Firstly, all leaf nodes are valid heaps. Since they have no subtree, we don't need to deal with those nodes. They are highlighted in green in this next picture. Our algorithm therefore starts at the first non-leaf node from the bottom. This node is at index (n-2)/2 where n is the total number of values in our heap.

![](./images/heapify2.png)

The heapify function takes the ***index*** of the root of the heapify routine (ie we know that nodes children are heaps, and we are looking at it from that node down.

### heapify(3)

First node to consider is the node with 5 (index 3). the left subtree is lower priority and the right subtree doesn't exist so we do nothing.

![heapify(3)](./images/heapify3.png)

### heapify(2)

Second node to consider is 3 (index 2). both 4 and 7 are bigger than 3 and thus have higher priority. However, 7 is higher priority than 4, so we swap these two values. 3 is now in a leaf node and thus we can stop.

![heapify(2)](./images/heapify4.png)

### heapify(1)

‌Next consider the node with 6. 6 is higher priority than 5 but not higher priority than 8, so we swap them. 6 is now in a leaf node and thus we can stop.

![heapify(1)](./images/heapify5.png)

### heapify(0)

Lastly we consider the node 1. both 8 and 7 have higher priority than 1, but 8 is higher priority than 7 and thus we swap 8 and 1 first.

![heapify(0) ](./images/heapify6.png)

At this point we need to heapify the subtree that now has 1 as it's root (index 1). We swap it with the higher priority child (6 in this case). Notice that because we won't need to do anything to the right subtree with 7 as root, as that subtree was not modified.

![heapify(1)](./images/heapify7.png)

After the final swap we have a proper max heap

![final heap](./images/heapify8.png)

Once the heap is built, we continuously remove the highest priority value from the heap and place it at the back of the array.

## Python Implementation of Heapify and Heap Sort

:::info Added for the Python edition
This section gives complete, tested Python code for the in-place algorithm described above.
:::

The `heapify()` function below follows the algorithm in the notes. It takes the list, the ***index*** `i` of the node to start at, and `n`, the number of elements at the front of the list that currently belong to the heap. (During the second half of heap sort, the sorted values at the back of the list are no longer part of the heap, so `n` shrinks.) Bigger values have higher priority, so it builds a max heap.

```python
from typing import Any


def heapify(mylist: list[Any], i: int, n: int) -> None:
    """Make the subtree rooted at index ``i`` a max heap.

    Only the first ``n`` elements of ``mylist`` belong to the heap. Both
    subtrees of ``i`` must already be max heaps.
    """
    left = 2 * i + 1
    right = 2 * i + 2
    largest = i
    if left < n and mylist[left] > mylist[largest]:
        largest = left
    if right < n and mylist[right] > mylist[largest]:
        largest = right
    if largest != i:
        # swap current node with the higher priority child, then fix that subtree
        mylist[i], mylist[largest] = mylist[largest], mylist[i]
        heapify(mylist, largest, n)


def build_max_heap(mylist: list[Any]) -> None:
    """Turn ``mylist`` into a max heap in place, in O(n) time."""
    n = len(mylist)
    # leaves are already heaps; start at the first non-leaf node from the bottom
    for i in range((n - 2) // 2, -1, -1):
        heapify(mylist, i, n)


def heap_sort(mylist: list[Any]) -> None:
    """Sort ``mylist`` in ascending order, in place. O(n log n), not stable."""
    build_max_heap(mylist)
    for end in range(len(mylist) - 1, 0, -1):
        # the root holds the largest value: move it to the open spot at the back
        mylist[0], mylist[end] = mylist[end], mylist[0]
        # the heap is now one element smaller; restore heap order from the root
        heapify(mylist, 0, end)
```

Notice that `(n - 2) // 2` uses integer division (`//`); in Python, `/` always produces a `float`, which cannot be used as an index. For the example above, $n = 8$, so the first node considered is index $(8-2)//2 = 3$, exactly as in the diagrams. Python's tuple assignment `a, b = b, a` swaps two values without a temporary variable.

Running it on the example from the diagrams:

```python
data = [1, 6, 3, 5, 8, 4, 7, 2]
build_max_heap(data)
print(data)

heap_sort(data)
print(data)
```

Output:

```text
[8, 6, 7, 5, 1, 4, 3, 2]
[1, 2, 3, 4, 5, 6, 7, 8]
```

The first line is the final max heap from the last diagram. Here is what the second phase does with it for the first few steps (the part after `|` is already sorted and is no longer part of the heap):

```text
[8, 6, 7, 5, 1, 4, 3, 2]     the heap
[7, 6, 4, 5, 1, 2, 3 | 8]    swap 8 with the last heap value, heapify(0) on 7 values
[6, 5, 4, 3, 1, 2 | 7, 8]    swap 7 with the last heap value, heapify(0) on 6 values
[5, 3, 4, 2, 1 | 6, 7, 8]    ...and so on until the heap has one value left
```

### Why heapify builds a heap in $O(n)$

:::info Added for the Python edition
This section explains a runtime fact that the analysis at the top of the page does not cover.
:::

At the top of this page, building a heap with $n$ separate insertions was shown to be $O(n \log n)$. Building it with `heapify()` from the bottom up is actually faster: $O(n)$. The reason is that most nodes are near the bottom of the tree, where `heapify()` has very little work to do. About half of the nodes are leaves (no work at all), about a quarter are one level above the leaves (at most 1 swap), about an eighth are two levels up (at most 2 swaps), and so on. Only the root can need $\log n$ swaps. Adding this up gives

$$
\frac{n}{4}\cdot 1 + \frac{n}{8}\cdot 2 + \frac{n}{16}\cdot 3 + \cdots = n \sum_{k \ge 1} \frac{k}{2^{k+1}} = n
$$

so the total is $O(n)$. The second phase still performs $n-1$ removals of $O(\log n)$ each, so heap sort as a whole remains $O(n \log n)$.

### Summary

| Property | Heap sort |
| --- | --- |
| Best, average and worst case time | $O(n \log n)$ |
| Extra memory | $O(1)$ (in place; the recursive `heapify` above uses $O(\log n)$ stack frames, which a `while` loop version avoids) |
| Stable? | No: equal values can change their relative order |

:::tip
In real Python programs, use the built-in `sorted()` or `list.sort()`. They use Timsort (with Powersort's merge strategy since Python 3.11), which is $O(n \log n)$ in the worst case, stable, very fast on partly sorted data, and implemented in C. Heap sort is worth learning because it sorts in place with a guaranteed $O(n \log n)$ worst case, and because the same heap ideas power `heapq`, priority queues, and algorithms such as Dijkstra's shortest path. If you only need the $k$ smallest or largest values, `heapq.nsmallest(k, data)` and `heapq.nlargest(k, data)` avoid sorting everything.
:::

The complete, tested code for this page is in `code/I-Heaps/heap_sort.py`.

## Practice Questions

:::info Added for the Python edition
These questions let you check your understanding of heapify and heap sort.
:::

1. Trace `build_max_heap()` on `[4, 10, 3, 5, 1]`. Which indexes is `heapify()` called on, and what is the final array?
2. Rewrite `heapify()` using a `while` loop instead of recursion.
3. How would you change the code to sort in *descending* order?
4. Show with a small example that heap sort is not stable. (Hint: sort `(key, label)` pairs by key only.)
5. Why does the second phase of heap sort loop `for end in range(len(mylist) - 1, 0, -1)` and not down to `0`?

:::tip Answer to question 1

$n = 5$, so we start at index $(5-2)//2 = 1$. `heapify(1)` does nothing, because 10 is bigger than both of its children (5 and 1). Then `heapify(0)` swaps 4 with its bigger child 10 and calls `heapify(1)`, which swaps 4 with 5 (4 is now a leaf, so it stops). The final max heap is `[10, 5, 3, 4, 1]`.

:::
