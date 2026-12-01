---
id: drawbacks-of-recursion
title: "Drawbacks of Recursion and Caution"
sidebar_position: 14
description: "The drawbacks of recursion"
---

# Drawbacks of Recursion and Caution

Recursion isn't the best way of writing code. If you are writing code recursively, you are probably putting on extra overhead. For example the factorial function could be easily written using a simple for loop. If the code is straight forward an iterative solution is likely faster. In some cases, recursive solutions are much slower. You should use recursion if and only if:

1. the problem is naturally recursive (you can state it in terms of itself)
2. a relatively straight forward iterative solution is not available.

Even if both conditions above are true, you still might want to consider alternatives. The reason is that recursion makes use of the run time stack. If you don't write code properly, your program can easily run out of stack space. You can also run out of stack space if you have a lot of data. You may wish to write it another way that doesn't involve recursion so that this doesn't happen.

## Recursion in Python: What to Watch Out For

:::info Added for the Python edition
This section covers the specific limits and costs of recursion in Python, and the standard ways around them.
:::

### 1. The recursion limit

Python does not let the run-time stack grow without bound. By default it allows about 1000 nested calls; going deeper raises `RecursionError: maximum recursion depth exceeded`. So a recursive function whose depth grows with the size of the data (such as a recursive factorial, or summing a list one element per call) fails for inputs of a few thousand items, even though the algorithm itself is correct.

```python
import sys

print(sys.getrecursionlimit())   # 1000
sys.setrecursionlimit(5000)      # allow deeper recursion (use with care)
```

Raising the limit is fine for a moderate increase, but it is not a general fix. Each frame uses real memory, and a limit that is far too high can make the interpreter crash instead of raising a clean error. If the depth of your recursion grows with the size of the input, prefer an iterative solution.

Recursion whose depth grows only *logarithmically* is not a problem. Binary search and merge sort, for example, only go about $\log_2 n$ calls deep, which is only about 30 for a list of a billion items.

### 2. No tail call optimisation

In some languages, a call that is the very last thing a function does (a *tail call*) can reuse the current stack frame instead of pushing a new one. This means a tail-recursive function uses no extra stack space and behaves like a loop. **Python does not do this**, and by design it never has: Guido van Rossum (Python's creator) chose to keep every frame so that tracebacks always show the full chain of calls. So in Python, rewriting a function in tail-recursive form does not save any stack space. If you want loop-like behaviour, write a loop.

```python
def factorial_tail(n: int, accumulator: int = 1) -> int:
    # Tail-recursive in form, but Python still pushes a new frame for every call,
    # so this hits the recursion limit just like the ordinary version.
    if n <= 1:
        return accumulator
    return factorial_tail(n - 1, n * accumulator)
```

### 3. Function calls are relatively expensive

Every Python function call creates a frame object, binds the arguments, and later tears it all down. That is much more work than one iteration of a loop. A recursive factorial in Python is noticeably slower than a `for` loop doing the same multiplications, and both are much slower than the built-in `math.factorial`, which is written in C.

### 4. Repeated work can make recursion extremely slow

The worst slowdowns come from recursive functions that solve the same smaller problem over and over. The classic example is the Fibonacci sequence, where $fib(0) = 0$, $fib(1) = 1$ and $fib(n) = fib(n-1) + fib(n-2)$:

```python
def fib_naive(n: int) -> int:
    """Return the nth Fibonacci number (fib(0) = 0, fib(1) = 1). O(2^n) calls."""
    global call_count
    call_count += 1
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)
```

The code is a direct translation of the definition, but `fib_naive(5)` calls `fib_naive(3)` twice, `fib_naive(2)` three times, and so on. The number of calls grows exponentially. (The `call_count` lines are only there to count calls.)

```python
call_count = 0
print(fib_naive(20), "computed with", call_count, "calls")
```

Output:

```text
6765 computed with 21891 calls
```

In general `fib_naive(n)` makes $2 \cdot fib(n+1) - 1$ calls, which is roughly $1.618^n$. `fib_naive(40)` makes over 300 million calls and takes a long time in Python.

**Fix 1: memoization.** Remember each answer the first time it is computed, and look it up the next time. Python's standard library does this for you with the `functools.lru_cache` decorator (or `functools.cache`, which is the same as `lru_cache(maxsize=None)`):

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_memo(n: int) -> int:
    """Same recursion, but each fib(k) is computed only once: O(n) calls."""
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)
```

Now each `fib_memo(k)` is computed only once, so `fib_memo(n)` runs in $O(n)$ time. `fib_memo(90)` returns `2880067194370816120` instantly. Note that memoization fixes the repeated work but not the depth: a first call to `fib_memo(5000)` still goes about 5000 calls deep and raises `RecursionError`. Memoization only works when the function's arguments are hashable (numbers, strings, tuples) and the function always gives the same result for the same arguments.

**Fix 2: iteration.** Build the answer from the bottom up with a loop. This needs no recursion, no cache, and only $O(1)$ extra memory:

```python
def fib_iterative(n: int) -> int:
    """Bottom-up Fibonacci: O(n) time, O(1) extra space, no recursion."""
    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous
```

| Version | Time | Extra memory | Limited by recursion limit? |
| --- | --- | --- | --- |
| `fib_naive` | $O(1.618^n)$ | $O(n)$ stack | yes |
| `fib_memo` (`lru_cache`) | $O(n)$ | $O(n)$ cache + $O(n)$ stack | yes, on a cold call |
| `fib_iterative` | $O(n)$ | $O(1)$ | no |

### 5. Replacing the run-time stack with your own stack

Some problems really are naturally recursive and have no simple loop solution, for example processing nested data or trees. If the data might be very deep, you can still avoid the recursion limit by managing a stack yourself. A Python list works well as a stack (`append` to push, `pop` to pop).

Here is a recursive function that adds up all the numbers in a nested list, and the same function written with an explicit stack:

```python
def sum_nested(data: list) -> int:
    """Recursively sum all integers in an arbitrarily nested list."""
    total = 0
    for item in data:
        if isinstance(item, list):
            total += sum_nested(item)
        else:
            total += item
    return total


def sum_nested_iterative(data: list) -> int:
    """Same result as sum_nested, using an explicit stack instead of recursion."""
    total = 0
    stack = [data]               # our own stack replaces the run-time stack
    while stack:
        current = stack.pop()
        for item in current:
            if isinstance(item, list):
                stack.append(item)
            else:
                total += item
    return total
```

Both return `28` for `[1, [2, 3], [[4]], [], [5, [6, [7]]]]`. For a list nested 5000 levels deep, `sum_nested` raises `RecursionError`, but `sum_nested_iterative` works, because our own stack is an ordinary list that can grow as large as memory allows.

All of the code in this section is tested in `code/C-Recursion/drawbacks.py`.

### Summary: when to use recursion in Python

- Use recursion when the problem is naturally recursive *and* the recursion depth stays small, for example $O(\log n)$ for divide-and-conquer algorithms like merge sort and binary search, or the height of a balanced tree.
- Avoid recursion when the depth grows linearly with the input size (one call per element). Use a loop instead.
- If a recursive function solves the same subproblem many times, add memoization with `functools.lru_cache`, or rewrite it bottom-up.
- If the problem is naturally recursive but the data can be very deep, use an explicit stack.

## Practice Questions

:::info Added for the Python edition
Test your understanding of the costs of recursion.
:::

1. Rewrite the recursive `sum_list` function from [Writing Recursive Functions](./writing-recursive-functions.md) as a loop. What is the largest list the recursive version can handle with the default recursion limit?
2. How many times does `fib_naive(6)` call `fib_naive(2)`? Draw the call tree to check.
3. Why does `@lru_cache` not help a function like `factorial(n)` that is only ever called once per argument?
4. Write a memoized recursive function that counts the number of ways to climb a staircase of `n` steps if you can take 1 or 2 steps at a time. Then write an iterative version.
