---
id: analysis-of-linear-search
title: "Example 1: Analysis of Linear Search"
sidebar_position: 7
description: "Example of analysis of a linear search"
---

# Example 1: Analysis of Linear Search

To look at how to perform analysis, we will start with a performance analysis of the following Python function for a linear search:

```python
def linear_search(my_list, key):
    for i in range(0, len(my_list)):
        if my_list[i] == key:
            return i

    return -1
```

## Assumptions

Looking at the code, we can see that there is a loop. The loop stops on one of two conditions, it reaches the end of the list or the key is found and the function returns i right away. So, what are the possibilities when I run this program?

1) key is not in the list... in that case loop stops when it gets to the end of the list

2) key is in the list... but where? If it is at the front, then loop stops right away, if it is in the back then it needs to go through all the elements... clearly these will both affect how many operations we carry out.

The worst case scenario is that of an unsuccessful search... the loop will need to run more times for that. If the search was successful however, where will the key be? To perform an average case scenario, we need to consider the likelihood of finding the key in each element. Now, making the assumption that the key is equally likely to be in any element of the list, we should expect to go through half the list on average to find key.

We will look at each of these in turn below

## Analysis of an Unsuccessful Search

Let *n* represent the size of the list my\_list.

Let *T(n)* represent the number of operations necessary to perform linear search on a list of *n* items.

Next we go through the code and count how many operations are done. We can do this by simply adding a comment to each line with the **total** operation count per line. That is we count how many operations are on that line **AND** the number of times that particularly line is done.

```python
def linear_search(my_list, key):
    for i in range(0, len(my_list)):     # n + 2
        if my_list[i] == key:            # n
            return i                     # 0

    return -1                            # 1
```

:::caution

In python3, range() and len() are both constant. Further, range() calls are done only once to determine the range() of values used for looping. This is not the same as testing the continuation condition in C/C++ which happens at top of every loop. Here, you loop through the entire range of values

We can only count `len(my_list)` as a single operation because its run time is constant: a Python list stores its length, so `len()` does not have to count the elements (see [Time complexity of operations on built-in types](https://docs.python.org/3/builtins/time-complexity.html)). If the complexity was something else, we would need to account for this in the analysis. For example, `key in my_list`, `my_list.index(key)`, `my_list.count(key)` and slicing such as `my_list[1:]` all look like one operation, but each of them loops over the list (or part of it) internally, so none of them can be counted as one operation.

:::

### Where do the counts come from?

- Firstly, n is the length of the list.

```python
def linear_search(my_list, key):
    for i in range(0, len(my_list)):    # n + 2 - reason:  you change the value of i each time you go through loop.
                                        # This change is done for every value between from 0 to n-1 inclusive.
                                        # Thus, i is changed n times in total. len() function call is constant,
                                        # range() in python3 is also constant.  Thus, we count those items as 1
                                        # each.  range() is only called once to get all the values loop must
                                        # iterate through

        if my_list[i] == key:           # n - reason: every time in loop you must count the == (note operator, not
                                        # symbol.  == is the operator.  You require two equal signs to type it out,
                                        # but it is not two operators.  You can count [] as an op if you want
                                        # if you do it, do it consistently or not at all)

            return i                    # 0 - reason: on an unsuccessful search this return never occurs

    return -1                           # 1 - reason: on an unsuccessful search, this return always occurs
```

Come up with the expression for T(n)

Recall that T(n) represents the total number of operations needed for an unsuccessful linear search. As such, we get T(n) by summing up the number of operations. Thus:

$$
\begin{aligned}
T(n) &= n + 2 + n + 1 \\
  &= 2n + 3
\end{aligned}
$$

The $2n$ comes from the 2 operations that we do each time through the loop (note that we have *n* elements in the list.) The $+ 3$ comes from the 3 operations that we always have to do no matter what (the loop runs $n$ times and causes $2n + 2$ operations.)

Thus the expression for the number of operations that is performed is:

$T(n) = 2n + 3$

Now, imagine $n$ becoming a very very large number. As $n$ gets bigger and bigger, the $3$ matters less and less. Thus, in the end we only care about $2n$ . $2n$ is the ***dominating term*** of the polynomial. This is similar to this idea. If you had 2 dollars, then adding 3 dollars is a significant increase to the amount of money you have. However, if you had 2 million dollars, then 3 dollars matter very little. Similarly, in order to find something in a list with 2 million elements by comparing against each of them, doing just 3 ops we need to do to find the range, length of list, and return matters very little.

Using the dominating term, we can say that the linear search algorithm has a run time that never exceeds the curve for n. In other words, linear search is $O(n)$

Now... can we actually prove this?

According to the formal definition for big-O

" $T(n)$ is $O(f(n))$" if for some constants $c$ and $n_0$, $T(n) \leq cf(n)$ for all $n \geq n_0$

In other words... to prove that $T(n) = 2n + 3$ is $O(n)$ we must find 2 constants $c$ and $n_0$ such that the statement $T(n)\leq cn$ is true for all $n \geq n_0$

The important part about this... is to realize that we can pick any constant we want as long as it meets the criteria. For $c$ , I can pick any number \> 2. I will pick 3 (there isn't a good reason for this other than 3\>2), thus c = 3. I will also pick 3 for $n_0$. The reason is that starting at n == 3, $2n+3 \leq 3n$

We can see this in the graph below. Here, we see $T(n) = 2n +3$ (blue) as well as the $cf(n) = 3n$ (orange). At n==3, the line for $2n+3$ falls under $3n$ and it never gets above it again as n gets bigger and bigger

![](./images/linearsearch-python.png)

Thus, we have proven that the function is $O(n)$ because we were able to find the two constants $c$ and $n_0$ needed for the $T(n)$ to be $O(n)$

This is also the reason why it did not matter if we counted the \[i\] operator. If we counted that operator, our function would be : $T(n) = 3n + 3$.

The dominating term would be 3n. We would need to pick a different c that is greater than 3 and a different $n_0$ but we would still be able to find these and thus, T(n) is still O(n).

## Analysis of a Successful Search

In the previous analysis, we assumed we wouldn't find the data and thus the worst possible case of searching through the entire list was used to do the analysis. However, what if the item was in the list?

Assuming that key is equally likely to be in any element, we would have to search through $n$ elements at worst (finding it at the last element) and $n \over 2$ elements on average.

Now since we will at some point find the item, the statement inside the if will also be performed while the return -1 will not.

If we assume that the worst case occurs and we do not find the item until we get to the last element our operation count would be:

```python
def linear_search(my_list, key):
    for i in range(0, len(my_list)):    # n + 2
        if my_list[i] == key:           # n
            return i                    # 1

    return -1                           # 0
```

When we add up our counts, we would end up with the same function.

If we assume we will only search half the list.. then what would we get?

```python
def linear_search(my_list, key):
    for i in range(0, len(my_list)):    # n/2 + 2
        if my_list[i] == key:           # n/2
            return i                    # 1

    return -1                           # 0
```

$$
\begin{aligned}
T(n) &= n/2 + 2 + n/2 + 1 \\
&= n + 3
\end{aligned}
$$

In this case, the dominating term is n. and thus T(n) is still O(n)

## A single-exit version of linear search

The original notes also analysed a version of linear search written the way it is often written in C/C++: there is only one `return`, the answer is kept in a variable `rc` (initialized to -1), and the loop condition is tested at the top of every iteration. It stops when it reaches the end of the list or when rc becomes something other than -1. rc changes only if key is found. In Python this needs a while loop, because a `for` loop over a `range` cannot also check `rc == -1` before each pass:

```python
def linear_search_while(my_list, key):
    rc = -1                                   # 1
    i = 0                                     # 1
    while i < len(my_list) and rc == -1:      # 4n
        if my_list[i] == key:                 # n
            rc = i                            # 0
        i += 1                                # n
    return rc                                 # 1
```

### Where do the counts come from?

- `rc = -1` is only ever done once per function call, there is one operator on that line, so the count is 1
- `i = 0` is also only done once per function call, so it is counted as 1
- `while i < len(my_list) and rc == -1` the operations `<`, `len()`, `and` and `==` happen for each loop iteration and since the loop happens n times, each of those 4 operations are multiplied by n. (Strictly, the condition is tested one more time when the loop ends; like the original notes, we leave that out since it only adds a constant.)
- `if my_list[i] == key` this is done every time we are in loop, loop runs n times, so count as n
- `rc = i` it is worth noting that because we are assuming our search is unsuccessful, the if statement never evaluates to true, thus, this line of code never runs. Thus, it is not counted
- `i += 1` happens once for each loop iteration, so it is counted as n
- `return rc` like the first initialization statement this return statement only happens once, so we count it as 1

Come up with the expression for T(n)

Recall that T(n) represents the total number of operations needed for an unsuccessful linear search. As such, we get T(n) by summing up the number of operations. Thus:

$$
\begin{aligned}
T(n) &= 1 + 1 + 4n + n + n + 1 \\
  &= 6n + 3
\end{aligned}
$$

The $6n$ comes from the 6 operations that we do each time through the loop. We have n elements in the list. Thus, the loop must run n times, doing $6n$ operations in total.

The $+ 3$ comes from the 3 operations that we always have to do no matter what.

Thus the expression for the number of operations that is performed is:

$T(n) = 6n + 3$

Now, imagine $n$ becoming a very very large number. As $n$ gets bigger and bigger, the $3$ matters less and less. Thus, in the end we only care about $6n$ . $6n$ is the ***dominating term*** of the polynomial. This is similar to this idea. If you had 6 dollars, then adding 3 dollars is a significant increase to the amount of money you have. However, if you had 6 million dollars, then 3 dollars matter very little. Similarly if you had to find something in a list with 6 million elements, the 3 extra operations matter very little.

Using the dominating term, we can say that the linear search algorithm has a run time that never exceeds the curve for n. In other words, linear search is $O(n)$

Now... can we actually prove this?

According to the formal definition for big-O

" $T(n)$ is $O(f(n))$" if for some constants $c$ and $n_0$, $T(n) \leq cf(n)$ for all $n \geq n_0$

In other words... to prove that $T(n) = 6n + 3$ is $O(n)$ we must find 2 constants $c$ and $n_0$ such that the statement $T(n)\leq cn$ is true for all $n \geq n_0$

The important part about this... is to realize that we can pick any constant we want as long as it meets the criteria. For $c$ , I can pick any number \> 6. I will pick 10 (there isn't a good reason for this other than its bigger than 6, and the math is easy to do in our head for the purposes of presenting this) c = 10. I will also pick 1 for $n_0$,

The following graph shows both $T(n) = 6n +3$ (blue) as well as the $cf(n) = 10n$ (orange). At some point, the line for $6n+3$ falls under $10n$ and it never gets above it after that point.

![Graph of T(n)=6n+3 and cf(n)=10n](./images/linearsearch.jpg)

Thus, we have proven that the function is $O(n)$ because we were able to find the two constants $c$ and $n_0$ needed for the $T(n)$ to be $O(n)$

This is also the reason why it did not matter if we counted the \[i\] operator. If we counted it,

$T(n) = 7n + 3$

The dominating term would be 7n but this is still O(n). The proof would go exactly the same way: with $c = 10$ and $n_0 = 1$, $7n + 3 \leq 10n$ is true when $n = 1$ ($10 \leq 10$) and stays true for all larger values of $n$.

### Successful search

Assuming that key is equally likely to be in any element, we would have to search through $n$ elements at worst and $n \over 2$ elements on average.

Now since we will at some point find the item, the statement inside the if will also be performed. Thus, we will have 4 operations that we must run through once:

```text
rc = -1
i = 0
rc = i
return rc
```

These other operations will also run for each iteration of the loop:

```text
i < len(my_list) and rc == -1   --> 4 operations
if my_list[i] == key            --> 1 operation
i += 1                          --> 1 operation
```

The difference is we do not expect that the loop would have to run through the entire list. On average we can say that it will go through half of the list.

Thus:

$T(n) = 6 \cdot 0.5n + 4 = 3n + 4$

Now... as we said before... the constant of the dominating term does not actually matter. $3n$ is still $n$. Our proof would go exactly as before for a search where the key would not found.

:::caution

One thing to note. If you compare the two versions of the code above, it would seem that the number of steps is higher in the single-exit version ($6n + 3$ instead of $2n + 3$). In the original notes, the same single-exit version was written in C/C++, and it also needed more steps than the Python `for` loop version. However, this does not mean that the C/C++ version of the code is slower. In fact generally speaking, you will find C/C++ code to run faster than python due to the way it is optimized and the way it runs. This is why any application where speed truly matters in real time is often written in C/C++. So you cannot compare the two in this manner! Algorithms analysis gives you performance only as a function of resource consumption. it does not translate directly into wall clock time!

:::

## Linear search in Python's standard library

:::info Added for the Python edition
Python already has linear search built in, and it has the same $O(n)$ growth rate.
:::

You will rarely write a linear search by hand in real Python code, because the language already provides it:

| Built-in | What it does | Growth rate |
|---|---|---|
| `key in my_list` | `True` if key is anywhere in the list | $O(n)$ |
| `my_list.index(key)` | index of the first match; raises `ValueError` if there is none (instead of returning -1) | $O(n)$ |
| `my_list.count(key)` | number of matches; always looks at every element | $\Theta(n)$ |

These are written in C inside the Python interpreter, so they run much faster than a Python loop, but they still look at the elements one by one, so their time still grows linearly. A tighter constant does not change the growth rate. If you need to search the same collection many times, a different data structure (a `set` or `dict`, or a sorted list with binary search) is the real fix.

`enumerate` is the more "Pythonic" way to write the loop, giving the index and the value together. The analysis is the same:

```python
def linear_search_enumerate(my_list: Sequence[Any], key: Any) -> int:
    """The same search written with enumerate (the more Pythonic style)."""
    for i, value in enumerate(my_list):
        if value == key:
            return i
    return -1
```

## Checking the analysis by running it

:::info Added for the Python edition
An instrumented copy of each version confirms the formulas above.
:::

`code/B-Algorithms-Analysis/linear_search.py` contains both versions of linear search, with type hints, plus copies that add to a counter wherever we counted an operation. Its tests confirm that an unsuccessful search on $n$ items costs exactly $2n + 3$ and $6n + 3$ operations, and that the constants used in the proofs above work. Here is the counter for the `for` loop version:

```python
def linear_search_op_count(my_list: Sequence[Any], key: Any) -> int:
    """Count operations done by linear_search (rules from the notes).

    for i in range(0, len(my_list)) -> 1 (len) + 1 (range) + 1 per iteration
    if my_list[i] == key            -> 1 per iteration (the == operator)
    return i / return -1            -> 1 (whichever one runs)
    """
    ops = 2                       # len() and range() are each called once
    for i in range(0, len(my_list)):
        ops += 1                  # i takes its next value
        ops += 1                  # ==
        if my_list[i] == key:
            return ops + 1        # return i
    return ops + 1                # return -1


for n in range(0, 300):
    assert linear_search_op_count(list(range(n)), -1) == 2 * n + 3
```

## Practice questions

:::info Added for the Python edition
Exercises on analysing linear search.
:::

1. What is the exact operation count of `linear_search` (the `for` loop version) when the key is at index 0? Is that a best case or a worst case, and why don't we usually analyse it?
2. Write `linear_search_last(my_list, key)` that returns the index of the **last** match (or -1). Analyse its worst case.
3. Explain why `my_list.count(key)` is $\Theta(n)$ even when key is the very first element.
4. A function calls `key in my_list` inside a loop that runs once for each of the $n$ items in another list. What is its big-O? How could a `set` help?
