---
id: how-to-do-an-analysis
title: "How to do an analysis in 5 steps"
sidebar_position: 9
description: "How to do an Analysis in 5 steps"
---

# How to do an analysis in 5 steps

Doing mathematical analysis can be intimidating. However, what you are really doing is simply explaining a thought process. This can be done in a fairly consistent step by step manner. This section looks at the steps you should take to do this and break down how to approach an analysis.

## Step 0: It is good to start by putting your code in.

:::info

If you are writing out an analysis for a lab or assignment, it is a good idea to start by providing the snippet of the code you are analyzing so that you have a reference.

:::

```python
def factorial (n):
    rc = 1

    # multiplying 1*x gives x, so we can skip it
    for i in range(2, n + 1):
        rc = rc * i
    return rc
```

:::tip

If you are copying code into a markdown page, you can use surround the code block with \`\`\` to do a block quote.

To format according to a language provide the name of the language after the third tick that precedes the block. For example:

````text
``` python

put your code here. code will be python syntax formatted

```
````

:::

## Step 1: Establish variables and functions (mathematical ones):

:::info

Similar to writing a program you want to declare your variables and function prototypes first. You need to do this to establish context... variables need a meaning, functions need a meaning. You need to state what they represent first. **These statements need to be placed above the code block**

:::

Let $n$ represent the value we are finding the factorial for

Let $T(n)$ represent number of operations needed to find n! using the code below:

## Step 2: Count your operations

:::info

In this step you are explaining how it is that you come up with your final equation. Essentially, you are establishing the logic behind the mathematical statement you will make in step 3

:::

Put the operation count in a comment beside each line of the code blurb. The loop runs n-1 times (i goes from 2 to n inclusive). Thus any operations that occur in the loop is counted as n-1.

```python
def factorial (n):
    rc = 1                                  # 1

    for i in range(2,n+1):                  # (n-1) + 1 + 1
                                                # (n-1) loop iterations
                                                # 1 more for + operator
                                                # 1 more for call to range function
        rc = rc * i                         # 2 (n-1)
                                                # 2 as there are two operators
                                                # (n-1) as loop runs n-1 times
    return rc                               # 1
```

## Step 3: Establish the Mathematical Expression for T(n)

:::info

Based on the counts from step 2, put together an expression for T(n) you can even express the condition for when the expression is true... for example

:::

We add up the operation counts in the comments

$T(n) = 1 + (n-1) + 1 + 1 + 2(n-1) + 1$

## Step 4: Simplify your Equation

:::info

When you first write out your expression in step 3, the formula isn't always a polynomial. You should start by simplifying your equation. You want to establish a mathematical equation of the form:

$T(n) = a_xn^x+a_{x-1}n^{x-1}+ a_{x-2}n^{x-2}...+a_1n+a_0$

:::

$$
\begin{aligned}
T(n) &= 1 + (n-1) + 1 + 1 + 2(n-1) + 1 \\
&= 3(n-1) +4 \\
&= 3n-3 +4 \\
&= 3n +1
\end{aligned}
$$

## Step 5: State your final result.

Therefore, $T(n)$ is $O(n)$

:::info

Once you have a polynomial, you can find the dominating term. This is the term that, as n becomes bigger and bigger, the other terms become so insignificant that they no longer matter. In this case the term is $3n$. Remove the constant 3. We don't need it because the definition of big-O allows us to stretch the curve. Putting it in will make it look like you don't understand the definition so typically you remove it.

:::

## Counting the operations of a loop written differently

The number you get in step 3 depends on exactly how the code is written. The original notes also analysed a version of factorial that manages the loop counter itself, the way a C/C++ `for` loop does: it starts `i` at 2, tests `i <= n` before every pass and adds 1 to `i` after every pass. In Python, that is a while loop:

```python
def factorial_while(n: int) -> int:
    rc = 1                      # 1
    i = 2                       # 1
    while i <= n:               # (n-1)  the test is done once per iteration
        rc = rc * i             # 2 (n-1)
                                    # 2 because two operators
                                    # (n-1) as loop runs n-1 times
        i += 1                  # (n-1)
    return rc                   # 1
```

As with the C/C++ version in the original notes, we count the `i <= n` test once per loop iteration and ignore the one final test that ends the loop.

### Step 3: Establish the Mathematical Expression for T(n)

We add up the operation counts in the comments

$T(n) = 1 + 1 + (n-1) + (n-1) + 2(n-1) + 1$

### Step 4: Simplify your Equation

$$
\begin{aligned}
T(n) &=1 + 1 + (n-1) + (n-1) + 2(n-1) + 1 \\
&= 4(n-1) +3 \\
&= 4n-4 +3 \\
&=4n -1
\end{aligned}
$$

### Step 5: State your final result.

Therefore, $T(n)$ is $O(n)$

:::info

Once you have a polynomial, you can find the dominating term. This is the term that, as n becomes bigger and bigger, the other terms become so insignificant that they no longer matter. In this case the term is $4n$. Remove the constant 4. We don't need it because the definition of big-O allows us to stretch the curve. Putting it in will make it look like you don't understand the definition so typically you remove it.

:::

Notice that the two versions have different operation counts ($3n + 1$ and $4n - 1$) but the same growth rate. That is exactly why we drop the constant in step 5: small differences in how the code is written (or which language it is written in) change the constants, not the shape of the curve.

## Checking your count by running the code

:::info Added for the Python edition
You can check an operation count by adding a counter to a copy of the function.
:::

If you are unsure about your count, make a copy of the function that adds to a counter everywhere you counted an operation, and compare the total to your formula for several values of $n$. This is from `code/B-Algorithms-Analysis/factorial.py`:

```python
def factorial_op_count(n: int) -> int:
    """Return the number of operations factorial(n) performs (n >= 1).

    Counting rules (same as the notes):
      rc = 1                -> 1
      for i in range(...)   -> 1 (range call) + 1 (the + in n + 1)
                               + 1 per loop iteration (assigning i)
      rc = rc * i           -> 2 per loop iteration (* and =)
      return rc             -> 1
    """
    ops = 1                     # rc = 1
    ops += 2                    # range() call and the + in n + 1
    for _ in range(2, n + 1):
        ops += 1                # i takes its next value
        ops += 2                # rc = rc * i
    ops += 1                    # return rc
    return ops


for n in range(1, 200):
    assert factorial_op_count(n) == 3 * n + 1
```

The file also checks the constants for the big-O proof: with $c = 4$ and $n_0 = 1$, $3n + 1 \leq 4n$ for every $n \geq 1$.

## A second worked example: a nested loop

:::info Added for the Python edition
The same 5 steps applied to a function with a loop inside a loop.
:::

**Step 0.** This function (from `code/B-Algorithms-Analysis/count_pairs.py`) counts how many pairs of values in a list add up to `target`:

```python
def count_pairs(numbers: Sequence[int], target: int) -> int:
    """Return how many pairs i < j have numbers[i] + numbers[j] == target."""
    count = 0
    n = len(numbers)
    for i in range(n):
        for j in range(i + 1, n):
            if numbers[i] + numbers[j] == target:
                count += 1
    return count
```

**Step 1.** Let $n$ represent the number of values in `numbers`. Let $T(n)$ represent the number of operations needed by `count_pairs` in the worst case for the loops, where no pair adds up to `target` (so `count += 1` never runs).

**Step 2.** The outer loop runs $n$ times. The inner loop runs $n - 1$ times when `i` is 0, $n - 2$ times when `i` is 1, and so on down to 0 times, so in total it runs

$$
(n-1) + (n-2) + \dots + 1 + 0 = \frac{n(n-1)}{2}
$$

times (see the Mathematics Review appendix for this sum).

```python
def count_pairs(numbers, target):
    count = 0                                     # 1
    n = len(numbers)                              # 2 (len call, =)
    for i in range(n):                            # 1 + n  (range call, then i changes n times)
        for j in range(i + 1, n):                 # 2n + n(n-1)/2
                                                      # 2n: a range call and a + each time the outer loop runs
                                                      # n(n-1)/2: j changes once per inner iteration
            if numbers[i] + numbers[j] == target: # 2 * n(n-1)/2  (+ and ==)
                count += 1                        # 0 (no pair matches)
    return count                                  # 1
```

**Step 3.**

$T(n) = 1 + 2 + 1 + n + 2n + \frac{n(n-1)}{2} + 2 \cdot \frac{n(n-1)}{2} + 1$

**Step 4.**

$$
\begin{aligned}
T(n) &= 5 + 3n + 3 \cdot \frac{n(n-1)}{2} \\
&= 5 + 3n + 1.5n^2 - 1.5n \\
&= 1.5n^2 + 1.5n + 5
\end{aligned}
$$

**Step 5.** The dominating term is $1.5n^2$, so $T(n)$ is $O(n^2)$. To prove it, pick $c = 2$: $1.5n^2 + 1.5n + 5 \leq 2n^2$ is the same as $n^2 - 3n - 10 \geq 0$, or $(n - 5)(n + 2) \geq 0$, which is true for every $n \geq 5$. So $c = 2$ and $n_0 = 5$ work. `count_pairs.py` checks both the count and these constants.

## Practice questions

:::info Added for the Python edition
Exercises to practise the 5 steps.
:::

Use the 5 steps to analyse each function. Then check your count by writing an instrumented copy, as shown above.

1. A function that returns the sum of a list:

   ```python
   def total(values):
       result = 0
       for v in values:
           result = result + v
       return result
   ```

2. A function that returns the largest value of a non-empty list using `for i in range(1, len(values)):`. What is the best case and worst case number of times the `if` body runs?
3. A function with two loops one after another (not nested), each running $n$ times. Is it $O(n)$ or $O(n^2)$?
4. A function where the loop variable doubles each time: `i = 1` then `while i < n: i = i * 2`. How many times does the loop run? (Hint: compare with the binary search analysis.)

Answers, with tested code, are in `code/B-Algorithms-Analysis/practice_answers.py`.
