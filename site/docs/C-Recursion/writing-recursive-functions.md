---
id: writing-recursive-functions
title: "Writing Recursive Functions"
sidebar_position: 11
description: "Writing recursive functions"
---

# Writing Recursive Functions

Recursive functions are sometimes hard to write because we are not used to thinking about problems recursively. However, if we try to keep the following in mind, it will make writing recursive functions a lot simpler. There are two things you should do:

1. state the base case (aka easy case). what argument values will lead to a solution so simple that you can simply return that value (or do a very simple calculation and return that value?
2. state the recursive case. if you are given something other than the base case how can you use the function itself to get to the base case
3. Recursion is about stating a problem in terms of itself. The solution to the current problem consists of taking a small step and restating the problem.

## Example: The factorial function.

Write a function that is given a single argument n and returns n!. n! = n\*(n-1)\*(n-2) ...2\* 1. For example 4! = 4 \* 3 \* 2 \* 1 , by definition, 0! is 1

How would you do it recursively?

Lets start with base case. What value of n is it easy to come up with the result of n!?

0 is easy.. by definition 0! is 1. 1 is also easy because 1! = 1

Thus, we can establish that any value 1 or less is a base case with result of 1.

Now, the recursive case... how can we state factorial in terms of itself?

Let's consider this example: $\begin{aligned} 
5! &= (5)(4)(3)(2)(1)\\ 
4! &= (4)(3)(2)(1)\\ 
\end{aligned}$

but consider another way to look at $5!$

$5! = (5)\underbrace{(4)(3)(2)(1)}_{4!}$

Thus, we can express above as:

$5! = (5)(4!)$

And in general:

$n! = n(n-1)!$

```python
def factorial(n: int) -> int:
    rc = 1                         # base case result
    if n > 1:                      # if n > 1 we have the recursive case
        rc = n * factorial(n - 1)  # rc is n * (n - 1)!
    return rc
```

:::tip

Recursion works by magic... ok it really doesn't but it might be easier to think of it that way. Essentially what recursion does is it starts with the idea that you already have a working function. (ie factorial already works). The base case actually ensures it does work at least for some values of n. The recursive case is simply using a working function to solve the problem. Don't think about it too much and it will be a lot easier to code.

:::

## Python Notes on the Factorial Function

:::info Added for the Python edition
This section points out a few things that are specific to writing this function in Python.
:::

- **No overflow.** Python integers have unlimited precision, so `factorial(25)` returns the exact value `15511210043330985984000000`. In languages with fixed-size integers (for example a 32-bit unsigned integer), the result is already wrong at $13!$ because it no longer fits.
- **Negative arguments.** In Python there is no "unsigned" integer type, so nothing stops someone from calling `factorial(-3)`. Our function treats every value of 1 or less as a base case and returns 1, which is not mathematically meaningful for negative numbers. A more defensive version could start with `if n < 0: raise ValueError("n must be >= 0")`.
- **Built-in version.** The standard library already has `math.factorial(n)`, which is written in C and is much faster. Writing our own version is about learning recursion, not replacing the library.
- **Recursion depth.** Each recursive call adds a frame to the run-time stack. `factorial(n)` needs about $n$ frames, so with Python's default recursion limit of 1000, `factorial(5000)` raises a `RecursionError`. See [Drawbacks of Recursion and Caution](./drawbacks-of-recursion.md) for ways to deal with this.

The full tested code for this chapter's factorial function is in `code/C-Recursion/factorial.py`.

## More Examples

:::info Added for the Python edition
Here are more recursive functions, each written by first stating the base case and then the recursive case.
:::

### Sum of a list

- **Base case:** an empty list (or an empty piece of a list) sums to 0.
- **Recursive case:** the sum is the first value plus the sum of the rest of the list.

```python
def sum_list(values: list[int], start: int = 0) -> int:
    """Return the sum of values[start:].

    Base case: an empty piece of the list sums to 0.
    Recursive case: first value + sum of the rest.
    The ``start`` index avoids copying the list with slicing on every call.
    """
    if start >= len(values):
        return 0
    return values[start] + sum_list(values, start + 1)
```

Notice that instead of slicing the list (`values[1:]`), which would copy it on every call, we pass along an index `start` that marks where the "rest of the list" begins. This is the same trick that merge sort and quick sort use later in the notes.

### Raising a number to a power

- **Base case:** anything to the power 0 is 1.
- **Recursive case:** $x^e = (x^{\lfloor e/2 \rfloor})^2$, multiplied by one extra $x$ when $e$ is odd.

```python
def power(base: float, exponent: int) -> float:
    """Return base ** exponent for exponent >= 0 using O(log exponent) calls.

    Base case: anything to the power 0 is 1.
    Recursive case: x^e = (x^(e//2))^2, times one extra x if e is odd.
    """
    if exponent < 0:
        raise ValueError("exponent must be >= 0")
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return half * half * base
```

Because the exponent is halved on every call, only about $\log_2 e$ calls are needed. This shows that the "smaller problem" does not have to be just one step smaller.

### Palindromes

- **Base case:** a string of length 0 or 1 is a palindrome.
- **Recursive case:** a string is a palindrome if its first and last characters match and the part in between is a palindrome.

```python
def is_palindrome(s: str, low: int = 0, high: int | None = None) -> bool:
    """Return True if s reads the same forwards and backwards.

    Base case: a piece of length 0 or 1 is a palindrome.
    Recursive case: the outer characters match and the inside is a palindrome.
    """
    if high is None:
        high = len(s) - 1
    if low >= high:
        return True
    if s[low] != s[high]:
        return False
    return is_palindrome(s, low + 1, high - 1)
```

### Counting digits

- **Base case:** a number less than 10 has 1 digit.
- **Recursive case:** removing the last digit (`n // 10`) leaves a number with one fewer digit.

```python
def count_digits(n: int) -> int:
    """Return the number of decimal digits in a non-negative integer n."""
    if n < 0:
        raise ValueError("n must be >= 0")
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)
```

Usage:

```python
print(sum_list([3, 1, 4, 1, 5]))     # 14
print(power(2, 10))                  # 1024
print(is_palindrome("racecar"))      # True
print(count_digits(2026))            # 4
```

These functions (plus a recursive `reverse_string`) are tested in `code/C-Recursion/recursive_examples.py`.

## Practice Questions

:::info Added for the Python edition
Try writing these recursively. For each one, state the base case and the recursive case before you write any code.
:::

1. Write `count_down(n)` that prints `n, n-1, ..., 1` and then `"Liftoff!"`.
2. Write `list_max(values, start=0)` that returns the largest value in a non-empty list without using `max()`.
3. Write `gcd(a, b)` using Euclid's rule: $\gcd(a, 0) = a$ and $\gcd(a, b) = \gcd(b, a \bmod b)$.
4. Write `count_occurrences(values, key, start=0)` that returns how many times `key` appears in `values`.
5. Write `binary_string(n)` that returns the binary representation of a non-negative integer as a string (for example `binary_string(6)` returns `"110"`). Hint: the last bit is `n % 2`.
