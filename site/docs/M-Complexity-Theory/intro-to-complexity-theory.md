---
id: intro-to-complexity-theory
title: "Complexity Theory"
sidebar_position: 53
description: "An introduction to Complexity Theory"
---

# Complexity Theory

# Introduction to Computational Theory

## Complexity Theory

Over the course of this semester, we have considered many different problems, data structures and algorithms. Aside from knowing what good solutions are to common problems, it is also useful to understand the theoretical aspects of computation. This section of the notes deal with computational theory. Computational theory is actually divided into several branches. This section of the notes will focus on the branch called complexity theory which essentially classifies the difficulty of problems based on the complexity of their solution. The difficulty is based on resource requirements (such as time or space requirements).

There are many complexity classes but for our discussion we are going to be focusing on just a few of these. In particular we are going to look at the computation classes for ***decision problems***. Decision problems are problems where for any given input, you will end up with a "yes" or "no" answer. These are the simplest answers.

### Undecidable Problems

Some problems like the halting problems are undecidable. The halting problem is described simply as this... is it possible to write a program that will determine if any program has an infinite loop.

The answer to this question is as follows... suppose that we can write such a program. The program InfiniteCheck will do the following. It will accept as input a program. If the program it accepts gets stuck in an infinite loop it will print "program stuck" and terminate. If the program does terminate, the InfiniteCheck program will go into an infinite loop.

Now, what if we give the InfiniteCheck the program InfiniteCheck as the input for itself.

If this is the case, then if InfiniteCheck has an infinite loop, it will terminate.

If infiniteCheck terminates, it will be stuck in an infinite loop because it terminated.

Both these statements are contradictory. and thus, such a program cannot exist.

#### The argument in Python

:::info Added for the Python edition
The same argument written as Python code you can run.
:::

Suppose someone gives us a function `halts(program)` that claims to return `True` if calling `program()` would eventually finish and `False` if it would loop forever. From it we can build `infinite_check`, which does the opposite of whatever `halts` predicts about it:

```python
from typing import Callable

Program = Callable[[], None]


def make_infinite_check(halts: Callable[[Program], bool]) -> Program:
    def infinite_check() -> None:
        if halts(infinite_check):  # "you will finish"...
            while True:            # ...so loop forever
                pass
        # "you will loop forever"... so finish immediately (print + stop)
        print("program stuck")

    return infinite_check
```

Whatever `halts(infinite_check)` returns is wrong:

- If it returns `True` ("it halts"), `infinite_check` runs `while True: pass` and never halts.
- If it returns `False` ("it loops forever"), `infinite_check` prints `program stuck` and halts right away.

This works for every possible `halts`, so no correct `halts` function can be written. The file `code/M-Complexity-Theory/halting_problem.py` tries two candidate checkers (one always answers "halts", one always answers "loops") and shows that both are fooled. It runs the program in a background thread with a timeout so the test itself doesn't hang.

Note that this does not stop you from writing tools that detect *some* infinite loops (linters and IDEs do). The result says only that no program can give the correct answer for *every* program.

## P vs NP

### P class Problems

P class problems are decision problems that can be solved in polynomial time. Note that linear is polynomial time, but so is quadratic... polynomial is essentially $n^c$ where *c* is a constant. For example, matrix multiplication is a polynomial class problem even though the solution is $n^2$

:::note
The straightforward algorithm for multiplying two $n \times n$ matrices uses three nested loops and takes $O(n^3)$ time. Either way, $n^2$ and $n^3$ are both of the form $n^c$, so the problem is solvable in polynomial time.
:::

:::info Added for the Python edition
Some problems from earlier in these notes are in P.
:::

Most of the problems solved earlier in these notes can be phrased as decision problems that are in P. For example:

- "Is the value `x` in this sorted list?" Binary search answers in $O(\log n)$.
- "Is this list sorted?" A single pass answers in $O(n)$: `all(a[i] <= a[i + 1] for i in range(len(a) - 1))`.
- "Is there a path from vertex `u` to vertex `v` in this graph?" Breadth-first search answers in $O(V + E)$.

### NP class Problems

When we talk about "hard" problems then, we aren't talking about the impossible ones like the halting problem. We are instead talking about problems where its possible to find a solution, just that no good solution is currently known.

The NP, in NP class stands for non-deterministic polynomial time. A non-deterministic machine is a machine that has a choice of what action to take after each instruction and furthermore, should one of the actions lead to a solution, it will always choose that action.

A problem is in the NP class if we can **verify** that a given positive solution to our problem is correct in polynomial time. In other words, you don't have to find the solution in polynomial time, just verify that a solution is correct in polynomial time.

Note that all problems of class P are also class NP.

#### Example: subset sum (solve vs. verify)

:::info Added for the Python edition
A worked Python example showing the gap between finding a solution and verifying one.
:::

**Subset sum** is a classic NP-complete decision problem: given a list of integers and a target, is there a subset of the numbers that adds up to exactly the target?

*Verifying* is fast. If someone claims "yes, use the numbers at these positions" (this claimed solution is called a *certificate*), we can check the claim in $O(n)$ time:

```python
def verify(numbers: Sequence[int], target: int,
           certificate: Sequence[int]) -> bool:
    """Polynomial-time verifier.

    certificate is a list of distinct indices into numbers. Runs in O(n):
    one pass to check the indices, one pass to add them up.
    """
    if len(set(certificate)) != len(certificate):
        return False                      # an index used twice is cheating
    if any(not 0 <= i < len(numbers) for i in certificate):
        return False
    return sum(numbers[i] for i in certificate) == target
```

*Solving* is a different story. The obvious algorithm tries every subset, and a list of $n$ numbers has $2^n$ subsets:

```python
from itertools import combinations

def solve_brute_force(numbers: Sequence[int],
                      target: int) -> tuple[Optional[list[int]], int]:
    """Exponential-time solver: try all 2**n subsets.

    Returns (indices of a subset that works or None, subsets examined).
    """
    examined = 0
    n = len(numbers)
    for size in range(n + 1):
        for subset in combinations(range(n), size):
            examined += 1
            if verify(numbers, target, subset):
                return list(subset), examined
    return None, examined
```

```python
nums = [3, 34, 4, 12, 5, 2]
answer, tried = solve_brute_force(nums, 9)
print("subset for 9:", [nums[i] for i in answer])   # subset for 9: [4, 5]
answer, tried = solve_brute_force(nums, 30)
print("no subset for 30 after trying", tried, "subsets")  # 64 subsets
```

When the answer is "no", brute force has to try all $2^n$ subsets, and every number added to the list doubles the work:

| n | subsets examined | at 1 microsecond each |
|---|---|---|
| 10 | 1,024 | about 1 millisecond |
| 20 | 1,048,576 | about 1 second |
| 40 | about $1.1 \times 10^{12}$ | about 13 days |
| 60 | about $1.15 \times 10^{18}$ | about 36,000 years |

Nobody knows an algorithm for subset sum (or any other NP-complete problem) whose running time is a polynomial in the size of the input. Finding one, or proving that none exists, is the P vs NP question described below.

:::tip
`code/M-Complexity-Theory/subset_sum.py` also includes a dynamic programming solution that runs in $O(n \cdot target)$ time. That looks polynomial but is called *pseudo-polynomial*: it grows with the *value* of `target`, and the value can be exponentially large compared to the number of digits needed to write it down. So it does not show that subset sum is in P.
:::

### NP-Complete Problems

A subset of the NP class problems is the NP-complete problems. NP-complete problems are problems where any problem in NP can be polynomially reduced to it. That is, a problem is considered to be NP-complete if it is able to provide a mapping from any NP class problem to it and back.

### NP-Hard

A problem is NP-Hard if any NP problem can be mapped to it and back in polynomial time. However, the problem does not need to be NP... that is a solution does not need to be verified in polynomial time.

## P vs NP

One of the [Millennium Prize Problems](https://en.wikipedia.org/wiki/Millennium_Prize_Problems) is the problem of P vs NP. It essentially asks whether every problem that can be verified in P time is also solvable in P time. In essence are all NP class problem (NP and NP complete) solvable in P time or not. This problem is easiest to visualize with the following diagram from wikipedia:

![Diagram of P vs NP problem.  source, wikipedia: https://en.wikipedia.org/wiki/P_versus_NP_problem ](./images/1280px-P_np_np-complete_np-hard-whitebg.png) The problem essentially is asking whether the diagram on the left is true or the diagram on the right is true.

The first diagram basically means that there will be some problems that are verifiable in P time but cannot be solved in P time. The second diagram means that any problem that can be verified in P time can also be solved in P time.

## Summary

:::info Added for the Python edition
A quick-reference summary of the classes on this page.
:::

| class | can be solved in polynomial time? | a "yes" answer can be verified in polynomial time? | examples |
|---|---|---|---|
| P | yes | yes | searching a sorted list, sorting, shortest paths, "is there a path from u to v?" |
| NP | not known in general | yes | everything in P, plus subset sum, graph colouring, "is there a route through all cities shorter than k?" (decision version of the travelling salesperson problem) |
| NP-complete | not known (if any one can be, then all of NP can be) | yes | subset sum, boolean satisfiability (SAT), 3-colouring, Hamiltonian cycle |
| NP-hard | not known, and the problem doesn't have to be in NP | not required | every NP-complete problem, plus the optimisation version of TSP ("find the shortest route") |
| Undecidable | no algorithm exists at all | | the halting problem |

In practice, when a problem turns out to be NP-complete, programmers usually do one of the following instead of searching for a fast exact algorithm:

- use an exact exponential algorithm when the input is small (brute force is fine for $n = 20$);
- use an *approximation algorithm* or *heuristic* that quickly gives a good, but not necessarily optimal, answer;
- use a specialised solver (for example SAT or integer programming solvers), which is often fast on real-world inputs even though its worst case is exponential.

## Practice questions

:::info Added for the Python edition
Some practice questions to check your understanding.
:::

1. Is "does this list contain a duplicate value?" in P? Describe a Python solution and give its running time.
2. Write a verifier for the decision version of graph 3-colouring: given a graph as an adjacency list and a dictionary mapping each vertex to a colour `0`, `1` or `2`, return `True` if no edge joins two vertices of the same colour. What is its running time?
3. Brute force for subset sum examines $2^n$ subsets. If your computer can check $10^9$ subsets per second, roughly how large can $n$ be if you are willing to wait one minute?
4. Explain why every problem in P is also in NP.
5. If someone found a polynomial-time algorithm for subset sum, what would that mean for every other problem in NP?

:::tip Answers

1. Yes. Put the values in a `set` and compare its length with the list's length: `len(set(a)) != len(a)` runs in $O(n)$ expected time. Sorting first and comparing neighbours is $O(n \log n)$.
2. `all(colour[u] != colour[v] for u in graph for v in graph[u])` checks every edge once (twice for an undirected graph), so it runs in $O(V + E)$, which is polynomial.
3. One minute is $6 \times 10^{10}$ checks. Since $2^{35} \approx 3.4 \times 10^{10}$ and $2^{36} \approx 6.9 \times 10^{10}$, $n$ can be about 35.
4. If you can *solve* the problem in polynomial time, you can verify a proposed "yes" answer by ignoring the certificate and solving the problem yourself, which also takes polynomial time.
5. Subset sum is NP-complete, so every problem in NP can be reduced to it in polynomial time. All of NP could then be solved in polynomial time, which would mean P = NP.

:::
