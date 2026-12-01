---
id: red-black
title: "Red Black Trees"
sidebar_position: 51
description: "Red Black trees"
---

# Red Black Trees

Red-Black Trees are binary search trees that are named after the way the nodes are coloured.

Each node in a red-black tree is coloured either red or black. The height of a red black tree is at most 2 \* log(n+1).

A red black tree must maintain the following colouring rules:

1. every node must have a colour either red or black.
2. The root node must be black
3. If a node is red, its children must be black (note that this also implies that red nodes cannot have red parents)
4. Every path from root to a ***null node*** must have exactly the same number of black nodes.

:::info

***null nodes*** are also sometimes called ***null leafs***. these are not really nodes.. they are the "nodes" that empty (`None`) child references point to... so when we think about counting black nodes we think about how many black nodes there are to every `None` in the tree

:::

## Insertion

We will begin our look at Red-Black trees with the bottom up insertion algorithm. This insertion algorithm is similar to that of the insertion algorithm we looked at for AVL trees/Binary search trees.

Insert the new node according to regular binary search tree insertion rules. Of the 4 colouring rules, the one rule we don't want to break is rule number 4. Everything we do is to avoid breaking rule 4 (every path from root to every null leaf has same number of black nodes). Thus, New nodes are added as red nodes. We then "fix" the tree if any of the rules are broken.

Note that because we inserted a red node to a proper red-black tree, the only 2 rules that might be broken are:

1. rule 2: root must be black
2. rule 3: red node must have black children

Rule 1 is pretty much not broken as we coloured it red. We also won't break rule 4 because we added a red node so the number of black nodes has not increased.

### General Insertion Algorithm

To insert into a red-black tree:

1. find the correct empty tree (like bst) and insert new node as a red node.
2. working way up the tree back to parent fix the tree so that the red-black tree rules are maintained.

### Fixing nodes:

- If root becomes red, change it to black.
  - This won't break any rules because you are just adding 1 black node to every branch of the tree, the number of black nodes increase by 1 everywhere. This can only happen as the root as it is the only node that is part of every path from root to null leaf
- If there are two red nodes in a row:
  
  - Identify the following nodes:
    
    - upper red node as the Parent (**P**)
    - the lower red node as the Child (**C**)
    - parent of parent is Grandparent (**G**)
    - sibling of Parent as Parent's sibling (**PS**)
  - if the **PS** is black
    
    - perform a rotation (look at G-\>P-\>C, if they form a straight line do a zig-zig(single) rotation, if there is a bend, do a zig-zag (double rotation)
    - after rotation exchange G's colour with the node that took over G's spot. In otherwords
      
      - make which ever node (depends if it was zigzig or zigzag rotation... it will either be **P** or **C**) that took over G's node black
      - make **G** red
  - if the **PS** is red
    
    - exchange the colour of the grand parent with its two children. In otherwords
      
      - **G** becomes red
      - **P** and **PS** becomes black

### Example

Starting with an empty tree let us take a look at how red-black tree insertions work.

In the pictures below, null nodes (empty subtrees) are denoted as black circles

![](./images/inline-b12b161c3b.png)

#### Insert 30

All nodes are inserted as red nodes:

![](./images/inline-2edbf6c7c7.png)

If the root is red, make it black:

![](./images/inline-9c4f5d0951.png)

#### Insert 50

Insert 50 as a red node, parent is black so we don't have to change anything

![](./images/redblack3.png)

#### Insert 40

Inserting 40 as a red node.

![](./images/redblack4.png)

Two red nodes in a row. Identify G, P, PS and C

- **P** - parent (upper red) - 50
- **C** - child (lower red) - 40
- **G** - grandparent 30
- **PS** - parent's sibling - null node to left of 30

What we do depends on colour of **PS.** In this case PS is black, so we will be fixing this with a rotation

The type of rotation depends on the configuration of G, P and C. If the path is from G to C is straight (both left or both right) do a zigzig (single) rotation. If it is angled (left then right or right then left) we need to do a zigzag (double) rotation.

![](./images/redblack5.png)

In this case, we need to do a zig zag (double) rotation.

Rotate first 40 and 50

![](./images/redblack6.png)

then rotate again with 30 and 40, this time doing a colour swap. A zigzag rotation is just an extra step that is needed to make the insertion path go in the same direction.

![](./images/redblack7.png)

After rotations are complete, we exchange the colour between the node that took over G's spot (40 in this case) and G. Thus, 40 becomes black and 30 becomes red.

![](./images/redblack8.png)

#### Insert 20

inserting 20 as a red node.

![](./images/redblack9.png)

Two red nodes in a row. Identify G, P, PS and C

- **P** - parent (upper red) - 30
- **C** - child (lower red) - 20
- **G** - grandparent - 40
- **PS** - parent's sibling - 50

What we do depends on colour of **PS.** In this case PS is red. Thus we exchange colours between G and its two children:

![](./images/redblack10.png)

Doing so breaks rule 2: roots must be black. Thus, we need to fix that. As it is the root, we can just change it to black without causing other problems.

![](./images/redblack11.png)

#### Insert 10

inserting 10 as a red node.

![](./images/redblack12.png)

Two red nodes in a row. Identify G, P, PS and C

- **P** - parent (upper red) -20
- **C** - child (lower red) - 10
- **G** - grandparent 30
- **PS** - parent's sibling - null node to right of 30

What we do depends on colour of **PS.** In this case, the parent's sibling is black (null nodes are black). Thus, we will fix this with a rotation. Rotations are always done with G as the root of the rotation (the A in the rotation diagram)

This time, the path from G to P to C is "left" then "left". Thus, we only need to perform a single rotation, followed by swapping the colours of G and the node that took G's spot.

![](./images/redblack13.png)

Finally we get:

![](./images/redblack14.png)

## Python implementation

:::info Added for the Python edition
A complete, tested Python implementation of the bottom-up insertion algorithm described above.
:::

### Representing nodes and colours

Each node stores its `colour` (the strings `"r"` and `"b"`, kept in the constants `RED` and `BLACK`) and a `parent` reference as well as `left` and `right`. The fixing step has to look *up* the tree (at P, G and PS), and the parent reference lets us do that without recursion. Null nodes are simply `None`, and the helper `_colour` treats `None` as black, exactly as the notes do.

```python
RED = "r"
BLACK = "b"


class RedBlackTree:
    class Node:
        def __init__(self, data: Any, colour: str = RED,
                     parent: Optional[RedBlackTree.Node] = None) -> None:
            self.data = data
            self.colour = colour
            self.parent = parent
            self.left: Optional[RedBlackTree.Node] = None
            self.right: Optional[RedBlackTree.Node] = None

    def __init__(self) -> None:
        self.root: Optional[RedBlackTree.Node] = None
        self._size = 0

    @staticmethod
    def _colour(node: Optional[RedBlackTree.Node]) -> str:
        """Null nodes (None) are black."""
        return node.colour if node is not None else BLACK
```

### Rotations

These are the same rotations used by AVL trees. With parent references there are a few more links to update: the node moving up must be attached to the old node's parent (or become the root), and the subtree that changes sides needs its `parent` updated.

```python
    def _replace_child(self, old: RedBlackTree.Node,
                       new: RedBlackTree.Node) -> None:
        """Make old's parent point at new instead of old."""
        parent = old.parent
        new.parent = parent
        if parent is None:
            self.root = new
        elif parent.left is old:
            parent.left = new
        else:
            parent.right = new

    def _rotate_left(self, a: RedBlackTree.Node) -> RedBlackTree.Node:
        """A's right child B moves up into A's spot; returns B."""
        b = a.right
        self._replace_child(a, b)
        a.right = b.left
        if b.left is not None:
            b.left.parent = a
        b.left = a
        a.parent = b
        return b

    def _rotate_right(self, a: RedBlackTree.Node) -> RedBlackTree.Node:
        """A's left child B moves up into A's spot; returns B."""
        b = a.left
        self._replace_child(a, b)
        a.left = b.right
        if b.right is not None:
            b.right.parent = a
        b.right = a
        a.parent = b
        return b
```

### Insertion and fixing

`insert` is the iterative BST insert from the BST chapter, except that the new node is red and remembers its parent. `_fix_after_insert` then follows the "Fixing nodes" rules above. While C and its parent P are both red, it finds G and PS:

- **PS is red**: recolour (G becomes red, P and PS become black) and continue checking from G, because G may now be a red node with a red parent.
- **PS is black** (including a `None` null node): do a zig-zig or zig-zag rotation with G as the root of the rotation, make the node that took over G's spot black and G red. That subtree's root is black again, so the fixing is finished.

When the loop ends, the root is coloured black. The root can only be red at this point if the recolouring reached the root, and making it black adds one black node to every path, which keeps rule 4.

```python
    def insert(self, data: Any) -> bool:
        """Insert data. Returns False if it was already in the tree."""
        parent = None
        curr = self.root
        while curr is not None:           # regular BST descent
            parent = curr
            if data < curr.data:
                curr = curr.left
            elif curr.data < data:
                curr = curr.right
            else:
                return False              # duplicate
        node = RedBlackTree.Node(data, RED, parent)  # new nodes are red
        if parent is None:
            self.root = node
        elif data < parent.data:
            parent.left = node
        else:
            parent.right = node
        self._size += 1
        self._fix_after_insert(node)
        return True

    def _fix_after_insert(self, c: RedBlackTree.Node) -> None:
        # Loop while there are two red nodes in a row (C and its parent P).
        while c.parent is not None and c.parent.colour == RED:
            p = c.parent
            g = p.parent       # exists: P is red so it is not the root
            ps = g.right if g.left is p else g.left

            if self._colour(ps) == RED:
                # PS red: exchange colours of G and its two children.
                g.colour = RED
                p.colour = BLACK
                ps.colour = BLACK
                c = g          # G is now red; it may clash with its parent
                continue

            # PS black: rotate with G as the root of the rotation.
            if g.left is p:
                if p.right is c:                 # left-right bend: zig-zag
                    self._rotate_left(p)         # first rotation (C and P)
                top = self._rotate_right(g)      # second / only rotation
            else:
                if p.left is c:                  # right-left bend: zig-zag
                    self._rotate_right(p)
                top = self._rotate_left(g)
            # Swap colours of G and the node that took over G's spot.
            top.colour = BLACK
            g.colour = RED
            break              # subtree root is black again: we are done

        self.root.colour = BLACK  # rule 2: root must be black
```

Python compares nodes with `is` (for example `g.left is p`), which checks whether two names refer to the *same object*. That is the Python equivalent of comparing two pointers.

### Checking the rules

The tests use an `is_valid` method that checks all four colouring rules, plus BST order and parent links, at every node. For rule 4 it returns the number of black nodes on the way down to a null node and asserts that the left and right sides agree:

```python
    def is_valid(self) -> bool:
        """Assert BST order, parent links and all four colouring rules."""
        assert self._colour(self.root) == BLACK, "rule 2: root must be black"

        def check(n: Optional[RedBlackTree.Node], lo: Any, hi: Any) -> int:
            """Returns the number of black nodes from n down to any None."""
            if n is None:
                return 1                      # null nodes are black
            assert n.colour in (RED, BLACK), "rule 1"
            assert lo is None or lo < n.data, "BST order violated"
            assert hi is None or n.data < hi, "BST order violated"
            for child in (n.left, n.right):
                if child is not None:
                    assert child.parent is n, "bad parent link"
            if n.colour == RED:
                assert self._colour(n.left) == BLACK, "rule 3: red-red"
                assert self._colour(n.right) == BLACK, "rule 3: red-red"
            left_bh = check(n.left, lo, n.data)
            right_bh = check(n.right, n.data, hi)
            assert left_bh == right_bh, "rule 4: black counts differ"
            return left_bh + (n.colour == BLACK)

        check(self.root, None, None)
        return True
```

### Usage: the example from these notes

The tests in `code/K-Augmented-Data-Structures/red_black_tree.py` insert 30, 50, 40, 20 and 10 and check the tree after every step against the pictures above. They also insert 10,000 sorted values and thousands of random values, checking the rules and the height bound $2 \log_2(n+1)$. `shape()` writes each node as its value followed by `r` or `b`:

```python
t = RedBlackTree()
for v in [30, 50, 40, 20, 10]:
    t.insert(v)
print(t.shape())
# ('40b', ('20b', ('10r', None, None), ('30r', None, None)), ('50b', None, None))
print(t.is_valid())   # True

sorted_tree = RedBlackTree()
for v in range(1, 1024):
    sorted_tree.insert(v)
print(sorted_tree.height())   # 18
```

With the same 1023 sorted values, an AVL tree has height 10 and a plain BST has height 1023. The red-black tree is less strictly balanced than an AVL tree (18 levels, within its guaranteed bound of $2 \log_2 1024 = 20$), but it gets there with fewer rotations.

:::note
Deletion from a red-black tree is not covered in these notes. It is noticeably more complicated than insertion, because removing a black node breaks rule 4 and fixing that needs several more cases.
:::

## Summary

:::info Added for the Python edition
Running times, a comparison with AVL trees, and practice questions.
:::

| | red-black tree | AVL tree |
|---|---|---|
| extra data per node | one colour (one bit), plus a parent reference in this implementation | one integer height |
| height | at most $2 \log_2(n+1)$ | below $1.44 \log_2(n+2)$ |
| search | $O(\log n)$ | $O(\log n)$ (slightly faster since the tree is shorter) |
| insert | $O(\log n)$, at most 2 rotations | $O(\log n)$, at most 2 rotations |
| delete | $O(\log n)$, at most 3 rotations | $O(\log n)$, possibly one rotation per level |

Because they do less restructuring when data changes, red-black trees are the usual choice for ordered maps and sets in standard libraries, for example C++'s `std::map` and Java's `TreeMap`. Python's built-in `dict` and `set` are hash tables instead: they are faster on average for lookups, but they don't keep keys in sorted order.

### Practice questions

1. Insert 10, 20, 30 into an empty red-black tree. Which case happens when 30 is inserted, and what is the final tree?
2. Continue from question 1 and insert 40. What is the colour of every node afterwards?
3. Why are new nodes always inserted as red, and not black?
4. In the "PS is red" case the loop continues from G, but in the "PS is black" case it stops. Why is it safe to stop?
5. A red-black tree has a black height of 3 (every path from the root to a null node passes 3 black nodes, not counting the null node). What is the smallest number of nodes it can have?

:::tip Answers

1. When 30 is inserted, P = 20 and C = 30 are both red, G = 10, and PS is the null node to the left of 10, which is black. G, P and C form a straight line, so a single (zig-zig) rotation makes 20 the root. Then 20 becomes black and 10 becomes red: 20b(10r, 30r).
2. 40 is red with a red parent 30, and PS = 10 is red, so recolour: 20 becomes red, 10 and 30 become black. 20 is the root, so it is turned black again. The final colours are 20b, 10b, 30b, 40r.
3. Adding a black node would add 1 to the black count of some paths and not others, breaking rule 4 immediately. Adding a red node can only break rules 2 and 3, which are easy to fix.
4. After the rotation, the node in G's old spot is black, so it cannot form a red-red pair with its parent. And the number of black nodes on every path through this subtree is the same as before the insertion, so nothing above it changes.
5. 7. The smallest tree with black height 3 is a perfect binary tree of 3 levels with all 7 nodes black.

:::
