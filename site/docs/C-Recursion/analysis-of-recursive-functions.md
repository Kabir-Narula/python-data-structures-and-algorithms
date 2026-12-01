---
id: analysis-of-recursive-functions
title: "Analysis of a Recursive Function"
sidebar_position: 13
description: "An example of analysis of a recursive function"
---

# Analysis of a Recursive Function

Performing an analysis of a recursive function is not all that different from performing an analysis of a non-recursive function. We are still going to use the same methodology to find a formula that will represent the number of operations required for a given data size. We will then use that formula to find a curve that best describes the resource usage growth rate.

## Analysis of Factorial function

How would we perform an analysis on the following piece of code?

```python
def factorial(n: int) -> int:
    rc = 1                         # base case result
    if n > 1:                      # if n > 1 we have the recursive case
        rc = n * factorial(n - 1)  # rc is n * (n - 1)!
    return rc
```

Start by declaring our mathematical variables and functions

Let $n$ represent the number we are finding the factorial of

Let $T(n)$ represent the number of operations it takes to find n! using our recursive function

Similar to iterative version of our code, we will simply count our operations:

```python
def factorial(n: int) -> int:
    rc = 1                         # 1
    if n > 1:                      # 1

        rc = n * factorial(n - 1)  # 3 + number of ops done by factorial(n-1)

                                   # There are 3 operators, but it also
                                   # calls factorial(n-1) so we must count
                                   # not just 3, but also all ops done by
                                   # factorial(n-1)

    return rc                      # 1
```

Now... by definition $T(n)$ represents the number of ops our function (factorial) requires/does when given $n$ as its argument. But this also means that $T(n-1)$ would represent the number of ops needed by our function to find (n-1)! (ie number of operations performed by our function when n-1 is passed in as the argument.

Thus, we can actually rewrite our count summary as follows:

```python
def factorial(n: int) -> int:
    rc = 1                         # 1
    if n > 1:                      # 1

        rc = n * factorial(n - 1)  # 3 + T(n-1)

    return rc                      # 1
```

Now... how do we solve this though? So, lets start by looking at our base cases. If n \<= 1, we do exactly 3 operations:

```text
rc = 1
n > 1
return rc
```

In other words, we can say the following:

$T(0) = 3 \\ 
T(1)=3$

Remember that $T$ is a function that represents how many operations our function requires to find factorial of the argument n. So if argument was 0, it takes 3 ops, if argument was 1, it takes 3 ops also. Notice how the analysis of this coincides with the base case of the recursive function

For n \>= 2, we do the following 6 operations + we need count number of ops in the recursive call:

```text
rc = 1                     <--- 1 op
n > 1                      <--- 1 op
return rc                  <--- 1 op
rc = n * factorial(n - 1)  <--- 3 operations, =, * and - ... also need to count
                                number of ops done by factorial(n - 1)
```

Thus, we can write the expression as following for the general $T(n)$ for n \>=2

$T(n) = 6 + T(n-1)$

Now... by definition T(n) represents the number of ops needed to find n! using our function. But this also means that T(n-1) would represent the number of ops needed to find (n-1) factorial using our function. Thus,

$T(n) = 6 + T(n-1)$

by the same token, we can say that

$T(n-1) = 6 + T(n-2) \\ 
T(n-2) = 6 + T(n-3)$

etc...

In other words T(n-1) = 6 + number of operations done by factorial(n-2). Similarly T(n-2) = 6 + number of operations done by factorial(n-3)

The above statement is true for all values of n \>= 2. However, we also know that:

$T(1) = 3$ and $T(0) = 3$

Thus, what we have is:

$\begin{aligned}
T(n) &= 6 + T(n-1) \\
 &= 6 + 6 + T(n-2) \\
  &= 6 + 6 + 6+T(n-3) \\
   ... \\
T(n) &= 6 + 6 + 6 + .... 6+ 3 
\end{aligned}$

There are a total of (n-1) 6's. We know this because we need to reach T(1) to get the 3.

Thus:

$T(n) = 6(n-1) + 3 = 6n-3$

Thus, $T(n)$ is $O(n)$

## Checking the Formula with Python

:::info Added for the Python edition
This section uses an instrumented version of factorial to confirm that the formula $T(n) = 6n - 3$ is correct.
:::

A good habit when you derive a formula is to check it against the real code. The function below is our factorial with a counter added. It counts operations exactly the way we did above: 1 for `rc = 1`, 1 for `n > 1`, 3 plus the count of the recursive call for `rc = n * factorial(n - 1)`, and 1 for `return rc`. It returns both the answer and the number of operations.

```python
def factorial_counted(n: int) -> tuple[int, int]:
    """Return (n!, number of operations performed) for the recursive factorial."""
    ops = 0
    rc = 1                                    # rc = 1
    ops += 1
    ops += 1                                  # n > 1
    if n > 1:
        sub_result, sub_ops = factorial_counted(n - 1)
        rc = n * sub_result                   # =, * and -
        ops += 3 + sub_ops                    # 3 + T(n-1)
    ops += 1                                  # return rc
    return rc, ops


for n in range(0, 8):
    value, ops = factorial_counted(n)
    print(f"n = {n}: {n}! = {value}, operations = {ops}")
```

Output:

```text
n = 0: 0! = 1, operations = 3
n = 1: 1! = 1, operations = 3
n = 2: 2! = 2, operations = 9
n = 3: 3! = 6, operations = 15
n = 4: 4! = 24, operations = 21
n = 5: 5! = 120, operations = 27
n = 6: 6! = 720, operations = 33
n = 7: 7! = 5040, operations = 39
```

Each time $n$ goes up by 1, the count goes up by 6, and for every $n \geq 1$ the count is exactly $6n - 3$. The file `code/C-Recursion/factorial_analysis.py` checks this for every $n$ from 0 to 499.

## Space Used by Recursion

:::info Added for the Python edition
This section explains that recursion also costs memory, which must be counted when analysing space.
:::

Recursion has a cost that does not show up in an operation count: each active call has its own frame on the run-time stack. When `factorial(n)` reaches its base case, there are $n$ frames for factorial on the stack at the same time (`factorial(n)`, `factorial(n-1)`, ..., `factorial(1)`). Each frame takes a constant amount of memory, so the recursive factorial uses $O(n)$ extra memory.

A loop version only needs a couple of variables, so its extra memory is $O(1)$:

```python
def factorial_iterative(n: int) -> int:
    """Return n! using a loop instead of recursion (no stack growth)."""
    rc = 1
    for i in range(2, n + 1):
        rc *= i
    return rc
```

Both versions do $O(n)$ multiplications, but only the recursive one can hit Python's recursion limit (see [Drawbacks of Recursion and Caution](./drawbacks-of-recursion.md)).

:::note

In this course we count each arithmetic operation as one operation. Python integers can grow without limit, though, and multiplying very large integers is not really a constant-time operation. For huge values of $n$, $n!$ has thousands of digits and each multiplication gets slower. This does not change the analysis method; it only means the "one operation" assumption is a simplification.

:::

## Common Recurrences

:::info Added for the Python edition
This table lists recurrences that appear often when analysing recursive algorithms, including the ones later in these notes.
:::

The same unrolling method used above works for many recursive functions. Here, $c$ is a constant amount of work done in a call apart from its recursive calls.

| Recurrence | Solution | Example |
| --- | --- | --- |
| $T(n) = T(n-1) + c$ | $O(n)$ | recursive factorial, sum of a list |
| $T(n) = T(n/2) + c$ | $O(\log n)$ | recursive binary search, fast power |
| $T(n) = T(n-1) + cn$ | $O(n^2)$ | selection sort written recursively, quick sort's worst case |
| $T(n) = 2T(n/2) + cn$ | $O(n \log n)$ | merge sort, quick sort's average case |
| $T(n) = 2T(n-1) + c$ | $O(2^n)$ | Towers of Hanoi |
| $T(n) = T(n-1) + T(n-2) + c$ | $O(2^n)$ (more precisely $O(1.618^n)$) | naive recursive Fibonacci |

For example, unrolling $T(n) = T(n/2) + c$ gives $T(n) = c + c + \dots + c + T(1)$, with one $c$ for each time $n$ can be halved before reaching 1. That happens about $\log_2 n$ times, so $T(n)$ is $O(\log n)$.

## Practice Questions

:::info Added for the Python edition
Use the method from this page to analyse these functions.
:::

1. Write the recurrence for `sum_list(values, start)` from [Writing Recursive Functions](./writing-recursive-functions.md), counting operations the same way as we did for factorial. Solve it and give the big-O.
2. The `power(base, exponent)` function on the same page halves `exponent` on every call. Write its recurrence and show that it is $O(\log n)$ where $n$ is the exponent.
3. What is the space complexity (stack frames) of `power`? Of `sum_list`?
4. A function `f(n)` does a constant amount of work and then calls `f(n - 1)` twice. Draw the tree of calls for `f(3)` and find how many calls `f(n)` makes in total.
