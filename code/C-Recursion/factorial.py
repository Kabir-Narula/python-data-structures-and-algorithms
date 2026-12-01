"""Recursive factorial, used throughout the Recursion chapter.

Covers:
- the recursive factorial function (Writing Recursive Functions page),
- the ``main()`` program traced on the run-time stack (How Does Recursion Work?),
- an iterative version and the RecursionError you get when recursing too deeply
  (Drawbacks of Recursion).
"""

import math
import sys
import traceback


def factorial(n: int) -> int:
    rc = 1                         # base case result
    if n > 1:                      # if n > 1 we have the recursive case
        rc = n * factorial(n - 1)  # rc is n * (n - 1)!
    return rc


def main() -> None:
    x = factorial(4)
    print(x)


def factorial_iterative(n: int) -> int:
    """Return n! using a loop instead of recursion (no stack growth)."""
    rc = 1
    for i in range(2, n + 1):
        rc *= i
    return rc


def broken_factorial(n: int) -> int:
    if n == 1:
        raise ValueError("reached the base case")
    return n * broken_factorial(n - 1)


def stack_depth_demo(n: int) -> list[str]:
    """Return a picture of the call stack while factorial(n) is at its deepest.

    Each entry is one frame, from the bottom of the stack (``main``) to the
    top (``factorial(1)``). This mirrors the diagrams on the
    "How Does Recursion Work?" page.
    """
    frames: list[str] = []

    def traced_factorial(k: int) -> int:
        frames.append(f"factorial({k})")
        if k == 1 or k == 0:
            snapshot.extend(frames)    # capture the stack at its deepest point
            rc = 1
        else:
            rc = k * traced_factorial(k - 1)
        frames.pop()                   # this frame is about to be popped
        return rc

    snapshot: list[str] = ["main()"]
    traced_factorial(n)
    return snapshot


if __name__ == "__main__":
    main()  # prints 24

    # basic values and base cases
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(4) == 24
    assert factorial(5) == 120
    # Python ints never overflow (a C++ unsigned int overflows at 13!)
    assert factorial(25) == 15511210043330985984000000
    for k in range(0, 200):
        assert factorial(k) == factorial_iterative(k) == math.factorial(k)

    # the stack picture at the deepest point of factorial(4)
    assert stack_depth_demo(4) == [
        "main()", "factorial(4)", "factorial(3)", "factorial(2)", "factorial(1)",
    ]

    # the traceback of broken_factorial(3) lists one frame per active call
    try:
        broken_factorial(3)
    except ValueError as error:
        frames = traceback.extract_tb(error.__traceback__)
        names = [frame.name for frame in frames]
        assert names[-3:] == ["broken_factorial"] * 3
    else:
        raise AssertionError("expected ValueError")

    # recursing deeper than the recursion limit raises RecursionError
    limit = sys.getrecursionlimit()
    try:
        factorial(limit + 100)
    except RecursionError:
        pass
    else:
        raise AssertionError("expected RecursionError")

    # the iterative version has no such limit
    assert factorial_iterative(limit + 100) == math.factorial(limit + 100)

    # raising the limit lets the recursive version go deeper
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(5000)
    try:
        assert factorial(3000) == math.factorial(3000)
    finally:
        sys.setrecursionlimit(old_limit)

    print("All factorial tests passed.")
