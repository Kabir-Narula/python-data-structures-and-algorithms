---
id: how-does-recursion-work
title: "How Does Recursion Work?"
sidebar_position: 12
description: "How does recursion work"
---

# How Does Recursion Work?

To understand how recursion works, we need to look at the behaviour of the run time stack as we make the function calls.

:::info

The runtime stack is a structure that keeps track of function calls and local variables as the program runs. When a Python program begins, the top-level code of the program (the module) runs in its own frame at the bottom of the stack. In our example, the program's main() function is called right away, so main() is placed on the run time stack along with all variables local to main(). Each time a function is called, it gets added to the top of the runtime stack along with variables and parameters local to that function. Variables below it become inaccessible. When a function returns, the function along with its local variables are popped off the stack allowing access to its caller and its callers variables.

:::

Suppose we have the following program:

```python
def factorial(n: int) -> int:
    rc = 1                         # base case result
    if n > 1:                      # if n > 1 we have the recursive case
        rc = n * factorial(n - 1)  # rc is n * (n - 1)!
    return rc


def main() -> None:
    x = factorial(4)
    print(x)


if __name__ == "__main__":
    main()
```

Lets trace what happens to it with respect to the run time stack (to keep the pictures simple, the frame for the top-level module code, which sits underneath main(), is not drawn):

Program begins, main() function is placed on stack along with local variable x.

![](./images/inline-8a8044c577.png)

factorial(4) is called, so we push factorial(4) onto the stack along with local variables n and rc.

![](./images/recursion2.png)

n is 4, and thus the if statement in line 3 is true, thus we need to call factorial(3) to complete line 4.

![](./images/recursion3.png)

:::info

Note that in each function call to factorial on stack there is a value for n and rc. Each n and rc are separate variables so changing it in one function call on stack will have no effect on values held in other factorial function calls on stack.

:::

Now, the n is 3 which makes the if statement true. Thus, we make a call to factorial(2).

![](./images/recursion4.png)

Once again, the if statement is true, and thus, we need to call factorial(1).

![](./images/recursion5.png)

Once we make this call though, our if statement is false. Thus, we return rc popping the stack

![](./images/recursion6.png)

Once it is returned we can complete our calculation for rc = 2. This is returned, popping the stack ![](./images/recursion7.png)

Once it is returned we can complete our calculation for rc = 6. This is returned, popping the stack ![](./images/inline-fc5f745b45.png)

Once it is returned we can complete our calculation for rc = 24. This is returned, popping the stack ![](./images/inline-3203180a60.png)

## Seeing the Stack in a Python Traceback

:::info Added for the Python edition
This section shows how Python reports the run-time stack when an error happens inside a recursive call.
:::

When an exception is raised, Python prints a *traceback*: a list of every frame that was on the run-time stack at that moment, oldest call first. Suppose we change the base case of `factorial` so that it fails when it reaches `n == 1`:

```python
def broken_factorial(n: int) -> int:
    if n == 1:
        raise ValueError("reached the base case")
    return n * broken_factorial(n - 1)


broken_factorial(3)
```

The traceback looks like this (file names will vary, and recent versions of Python also underline the failing call with `~` and `^` characters):

```text
Traceback (most recent call last):
  File "demo.py", line 7, in <module>
    broken_factorial(3)
  File "demo.py", line 4, in broken_factorial
    return n * broken_factorial(n - 1)
  File "demo.py", line 4, in broken_factorial
    return n * broken_factorial(n - 1)
  File "demo.py", line 3, in broken_factorial
    raise ValueError("reached the base case")
ValueError: reached the base case
```

Read it from top to bottom and you see the stack being built: the module frame (`<module>`), then `broken_factorial(3)`, `broken_factorial(2)`, and finally `broken_factorial(1)`, the frame at the top of the stack where the error happened.

## Python's Recursion Limit and RecursionError

:::info Added for the Python edition
This section explains what happens in Python when recursion goes too deep.
:::

Each call to `factorial` above adds one frame to the stack, so `factorial(n)` needs about $n$ frames at its deepest point. The run-time stack is not infinite. To protect the program from crashing, Python limits how deep the stack may get. The default limit is 1000 frames, and if a program goes past it, Python raises a `RecursionError`:

```python
import sys

print(sys.getrecursionlimit())   # 1000 by default
factorial(5000)                  # RecursionError: maximum recursion depth exceeded
```

There are two common causes:

1. **A missing or unreachable base case.** If the recursive case never moves toward the base case (for example, calling `factorial(n)` instead of `factorial(n - 1)`), the recursion never stops. This is a bug, and the `RecursionError` is Python's way of telling you about it instead of running forever.
2. **Legitimately deep recursion.** The algorithm is correct but needs more frames than the limit allows, as with `factorial(5000)`.

For the second case you can raise the limit with `sys.setrecursionlimit()`:

```python
import sys

sys.setrecursionlimit(5000)
factorial(3000)                  # now works
```

Use this with care. The limit exists because every frame uses memory, and setting the limit far too high can crash the interpreter outright instead of giving you a clean `RecursionError`. Usually a better fix is to rewrite the function without recursion (a loop, or an explicit stack you manage yourself). We discuss this more in [Drawbacks of Recursion and Caution](./drawbacks-of-recursion.md).

You can run the code from this page, including tests for the recursion limit, from `code/C-Recursion/factorial.py`.
