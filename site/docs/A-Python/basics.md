---
id: basics
title: "The Basics"
sidebar_position: 2
description: "TBD"
---

# The Basics

This section looks at the basics of Python programming.

## Interpreted vs Compiled

Python is both interpreted and compiled but these terms are complicated. JavaScript is an example of an interpreted language, where the source gets turned into machine language as it runs. C/C++ are examples of languages that are compiled. When you run a c++ compiler, the program doesn't actually run, instead it translates your c++ code into executable that you can then run.

However Python is a little different. You can run a Python program without ever compiling it. You can also compile a Python program but what you get isn't an executable in the C/C++ sense which is compiled for your machine. Instead, you get the program translated into bytecode. When you run the compiled program, that byte code is translated into your computer's machine language.

## The Python Shell

The Python shell allows you to run python code without saving it to a file. It can be a quick way for you to test out some snippet of code. You can spin up a python shell by typing python at the command prompt

## Comments

Use # at start of line to create a comment

```python
# this is a comment
```

## Basic Types and Variables

In C, when you declare a variable you have to state the data type of that variable. You think about the variable as a name for an area of memory that can hold stuff.

Unlike C, it is better to think of variables in python as labels. All variables have a value association with it, you don't just go around declaring storage like you do in C.

### Naming rules:

Here are the naming rules:

- you can use letters, numbers and underscores in names
- variables names begin with letters and underscores, never numbers
- spacing is not allowed in variable names
- avoid python keywords for variable names

Naming Conventions:

- use snake case `this_is_a_variable_name`
- use lower case for variable names
- use ALLCAPS for constants.
- capitalize first word of class names without using \_ between ThisIsAClassName

### Strings

Strings are created by using either double quotes or single quotes:

```python
"this is a string"
'this is also a string'
```

Since both are strings, the one you use could depend on what you want to say. For example, if your statement involves an apostrophes, use double quotes

```python
"Python's string declarations are neato!"
```

Similarly if you need to use double quotes in your string, you can use single quotes to declare it

```python
'"Coffee is a way of stealing time that should by rights belong to your older self" - Terry Pratchett'
```

If you need both.. you will need to use the escape \\ character

```python
"\"It’s still magic even if you know how it’s done\" - Terry Pratchett"
```

### Numbers

Just like C/C++ you can have integers or floating point values. Unlike C/C++ you don't specify the number of bits used to represent the numbers.

To create an integer, write a number without decimal points

```python
x = 5
```

x is an integer

To create a floating point add a decimal point

```python
y = 5.0
```

y is a floating point

#### Numeric Operators

The following mathematical operators are available

- **+** - addition
- **-** - subtraction
- **\*** - multiplication
- **/** - division
- **//** - integer division
- **%** - modulus
- **\*\*** - exponent

#### Mathematical expressions

Mathematical expressions follow most of the same rules as C/C++ but there are some differences:

- when using dividing 2 integers, C/C++ truncates the decimal points 14/5 = 2 for example. Python results in the floating point result of the division. 14/5 = 2.8
- the modulo operation % following proper mathematical mod rules when dealing with negative values. In C/C++ it just negates the results. thus -9 % 5 = -4. In python, -9 % 5 = 1, because -9/5 = -1.8, taking the floor of this gives -2. -2 \* 5 + 1 = -9
- you can use \_ to make it easier to specify the number `x = 1_000_000_000` for example to specify 1 billion.

#### Integers never overflow

:::info Added for the Python edition
Python integers behave differently from C/C++ integers in ways that matter for algorithms.
:::

Python integers have no fixed size: they grow to as many digits as needed, so they never overflow. `2 ** 100` is exactly `1267650600228229401496703205376`. This means a few classic C/C++ worries (such as computing the middle of two indexes with `(low + high) // 2` overflowing) do not apply in Python. The price is that arithmetic on very large integers is no longer a single constant-time operation; the work grows with the number of digits.

Also note that `//` rounds *down* (toward negative infinity), not toward zero: `-14 // 5` is `-3`, and that is exactly why `-9 % 5` is `1` (Python guarantees `(a // b) * b + a % b == a`).

```python
assert 14 / 5 == 2.8           # / always gives a float
assert 14 // 5 == 2            # // is integer (floor) division
assert -14 // 5 == -3          # floor, not truncation toward zero
assert -9 % 5 == 1             # result has the sign of the divisor
assert 2 ** 100 == 1267650600228229401496703205376   # ints never overflow
```

## Selection

In general python selection is done using if/else type of statements. Pre python 3.10 there are no equivalency of a switch statement. It is recommended that you keep to the if/else type of construct for selection.

In Python, indentation really matters. there are no brackets. If you want something to be part of an if block, make sure they are indented the same way inside the if statement.

For example, in C, if you set `x` to 5 and then wrote an `if (x == 3)` with no curly brackets, followed by two indented statements that print "bananas" and "oranges", the result output would be:

```text
oranges
```

In C, an `if` without curly brackets only controls the single statement right after it, so the indentation doesn't matter. You would normally wrap it all up using `{}` if you wanted to have both statements to be done when x == 3.

In python there are no brackets. Instead, if you indent both statements then they are part of the if block. If you don't indent the second statement then it is not.

```python
x = 5
if x == 3:
    print("bananas")
print("oranges")         # not indented: not part of the if
```

prints:

```text
oranges
```

while

```python
x = 5
if x == 3:
    print("bananas")
    print("oranges")     # indented: part of the if
```

prints nothing at all, because both statements belong to the if block and x is not 3.

:::info Added for the Python edition
Use 4 spaces for each level of indentation and never mix tabs and spaces in the same file. Python 3 refuses to run code that mixes them inconsistently (it raises a `TabError`).
:::

### Boolean expressions

Boolean expressions are thing that evaluate to True or False. Values of basic types can be compared using the same comparison operators as C/C++. For strings, the comparison is alphabetical ordering, thus "apple" \< "banana", but "Banana" \< "apple" (because "B" comes before "a")

Boolean operators:

In C/C++ the boolean operators &&, \|\|, ! are replaced by ***and***, ***or*** , ***not***

#### zero vs non-zero

zero is false, everything else is true. This is same as C/C++

:::info Added for the Python edition
Python extends this rule to other types, which you will see in a lot of Python code.
:::

In Python, the following are all treated as false in an `if` or `while` condition: `0`, `0.0`, `""` (empty string), `[]` (empty list), `{}` (empty dictionary), `set()` (empty set) and `None`. Almost everything else is true, including `"0"` and `[0]` (they are not empty). So `if my_list:` means "if the list is not empty", and `while current:` is a common way of looping until a reference becomes `None`. When you are specifically checking for `None`, write `if current is None:` (or `is not None`), because `is` checks identity and is clearer than relying on truthiness.

#### Lazy Evaluation

Similar to C/C++, the boolean operators are lazily tested. This means that for a boolean expression that uses an ***and*** expression, if the left operand is false, the right operand will not be evaluated because the entire boolean expression can never be true

Similarly when given an expression that uses an ***or*** expression, if the left operand is true, the right operand will not be evaluated because the entire boolean expression will never be false

```python
def truthy():
    print("it's true!")
    return True

def falsey():
    print("it's false!")
    return False

print ("true or false result: ")
truthy() or falsey()

print("\nfalse or true result: ")
falsey() or truthy()

print ("\ntrue and false result: ")
truthy() and falsey()

print("\nfalse and true result: ")
falsey() and truthy()
```

results in:

```text
true or false result:
it's true!

false or true result:
it's false!
it's true!

true and false result:
it's true!
it's false!

false and true result:
it's false!
```

### Syntax:

An if statement

```python
if <boolean expression>:
	statement1
	statement2
	...
```

if/else statement

```python
if <boolean expression>:
	statement1
	statement2
	...
else:
	statement3
	statement4
	...
```

if/else if/else if/...else

```python
if <boolean expression>:
	statement1
	statement2
	...
elif <boolean expression>:
	statement3
	statement4
	...
elif <boolean expression>:
	statement5
	statement6
	...
...
else:
	statement7
	statement8
	...
```

### The match statement (Python 3.10+)

:::info Added for the Python edition
Python 3.10 added `match`, which covers the cases where you might use a switch statement in C/C++.
:::

A `match` statement compares a value against a series of `case` patterns and runs the first one that matches. `_` is the "default" case that matches anything. Unlike a C/C++ switch, there is no fall-through and no `break`, and patterns can also take apart lists and tuples:

```python
def describe(command: str) -> str:
    """match/case example (Python 3.10+)."""
    match command.split():
        case ["go", direction]:
            return f"going {direction}"
        case ["look"]:
            return "looking around"
        case ["quit" | "exit"]:
            return "bye"
        case _:
            return "unknown command"


print(describe("go north"))   # going north
print(describe("exit"))       # bye
print(describe("dance"))      # unknown command
```

For simple choices, if/elif/else is still perfectly fine and is what most code in these notes uses.

## Lists

This is similar in nature to C++ arrays but also quite different at the same time.

Unlike C++ arrays, when you declare a list, you do not specify a capacity. As you add items, the list will grow as needed.

To use a list, declare a variable and initialize it with a list of values:

```python
my_list = [0, 2 , 3]
```

The other major difference between lists in Python and arrays in C++ is that items in Python lists can be of different types. For example, in C++, you cannot store integers and strings in the different elements of the same array. Every element must be of the same type.

In Python, every element in the list can have a different type.

```python
my_list = [1 , 2 , "hello", "world", 1.5]
```

To access a particular element, you index into the list. Indexing starts at 0 just like in C

```python
my_list = [1 , 2 , "hello", "world", 1.5]
print(my_list[3])
```

This above code will output:

```text
world
```

### list assignments

When you assign a variable list to another list variable, duplicates are not made, instead they are simply different names referring to the same list. This is similar to how we might think about array assignments in C/C++

```python
list1 = [1,2,3,4]
list2 = list1
list2[1] = 50
print(list1)  # output: [1, 50, 3, 4]
```

both list1 and list2 refer to the same list so any changes made through one list, the other list is also modified

### Copying lists

:::info Added for the Python edition
How to make a real copy of a list, and a common trap with lists of lists.
:::

If you do want a separate list, make a copy. `list1.copy()`, `list1[:]` and `list(list1)` all make a **shallow** copy: a new outer list whose elements refer to the same objects as the original. For a list of lists, the inner lists are still shared. `copy.deepcopy()` copies everything, all the way down.

```python
import copy

original = [[1, 2], [3, 4]]
shallow = original.copy()               # same as original[:] or list(original)
deep = copy.deepcopy(original)
shallow[0].append(99)
print(original[0])   # [1, 2, 99]  - inner lists are shared
print(deep[0])       # [1, 2]      - deep copy is independent
```

The same idea explains a classic bug when building a 2D grid. `[[0] * 3] * 3` makes **one** inner list and puts three references to it in the outer list, so changing one row changes all of them. Use a list comprehension instead so that each row is a new list:

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)   # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]  - not what we wanted

grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1
print(grid)   # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

### How Python lists work and what operations cost

:::info Added for the Python edition
A Python list is a dynamic array; knowing this tells you which list operations are fast.
:::

Internally, a Python list is a **dynamic array**: a block of memory holding references to the elements, with some extra room at the end. When the room runs out, Python allocates a bigger block and copies the references across. This is why indexing is fast (Python can compute where element `i` is) and why adding at the end is fast on average, while inserting or removing at the front is slow (everything after that position has to move). You will study this structure in the Lists chapter. The costs below are from the official [Python documentation](https://docs.python.org/3/builtins/time-complexity.html) (the notation is explained in the Algorithms Analysis chapter):

| Operation | Example | Cost |
|---|---|---|
| Index / assign by index | `my_list[i]`, `my_list[i] = x` | $O(1)$ |
| Length | `len(my_list)` | $O(1)$ |
| Add to the end | `my_list.append(x)` | $O(1)$ on average |
| Remove from the end | `my_list.pop()` | $O(1)$ |
| Insert / remove at position k | `my_list.insert(k, x)`, `my_list.pop(k)` | $O(n - k)$, so $O(n)$ at the front |
| Search | `x in my_list`, `my_list.index(x)` | $O(n)$ |
| Slice | `my_list[i:j]` | $O(j - i)$ (it copies) |
| Sort | `my_list.sort()`, `sorted(my_list)` | $O(n \log n)$ |

## Dictionaries

A dictionary is a set of key-value pairs. To create a dictionary. Syntactically it resembles the definition of JavaScript objects. The keys can be any basic types, strings or numbers

```python
my_dictionary = {<key1>:<value>, <key2>:<value>...}
print(my_dictionary)
```

A dictionary lets you find values based on keys quickly.

```python
my_dictionary = {"key1": 5, "key2":6, 7:15}
print(my_dictionary["key1"])  # output 5
```

You can add to a dictionary by assignment

```python
my_dictionary = {"key1": 5, "key2":6}
my_dictionary["key3"] = 7
print(my_dictionary["key3"])  # output 7
```

:::info Added for the Python edition
A few more dictionary details that come up constantly in DSA code.
:::

- Python dictionaries are **hash tables** (covered later in these notes). Looking up, adding and removing a key takes $O(1)$ time on average, no matter how many keys there are.
- Keys must be *hashable*, which in practice means immutable: numbers, strings and tuples work as keys, but lists and dictionaries do not.
- Looking up a key that isn't there raises a `KeyError`. Use `key in my_dictionary` to test first, or `my_dictionary.get(key, default)` to get a default value instead.
- Since Python 3.7, dictionaries remember the order in which keys were inserted.

## Iteration

### For Loops

A for loop is a counting loop in python.

```python
for variable in range(start,end):
	...
```

The above for loop is equivalent to a C/C++ counting for loop that starts `variable` at `start`, keeps going while `variable < end`, and adds 1 to `variable` after each pass. Written out with a Python while loop, that is:

```python
variable = start
while variable < end:
	...
	variable += 1
```

Furthermore, you can also use it to iterate through lists:

```python
my_list=[5, 4, 3, 2, 1]

for number in my_list:
	print(number)
```

#### More about for loops

:::info Added for the Python edition
Details of `range` and `for` that matter when you translate algorithms into Python.
:::

- `end` itself is not included: `range(2, 6)` gives 2, 3, 4 and 5. `range(end)` is short for `range(0, end)`, and a third argument sets the step, for example `range(10, 0, -3)` gives 10, 7, 4, 1. Counting down to 0 inclusive is `range(n - 1, -1, -1)`.
- Unlike the C/C++ loop, assigning a new value to the loop variable inside the body does not change which value comes next; each pass simply takes the next value from the range. If an algorithm needs to move its index in unusual ways (for example binary search), use a while loop.
- If you need both the index and the value, use `enumerate`: `for i, value in enumerate(my_list):`.
- Do not add or remove items from a list while a for loop is iterating over that same list; loop over a copy (`for x in my_list[:]:`) or build a new list instead.

### While Loops

```python
i = 1

while i < 10:
  print(i)
  i += 1
```

A while loop can be very useful when there is no clear end... for example, if you were trying to do interactive input until some criteria is met.

## Functions

To declare a function in python use the following syntax

```python
def function_name(argument_list):
	...
```

You can call the function by using the function name and supplying arguments to the function

### More about functions

:::info Added for the Python edition
Features of Python functions that you will meet throughout these notes.
:::

**Type hints.** The code in this edition adds *type hints* that document what a function expects and returns. Python does not enforce them when the program runs, but editors and tools such as `mypy` use them to catch mistakes.

```python
def greet(name: str, greeting: str = "Hello") -> str:
    """Default argument example."""
    return f"{greeting}, {name}!"


print(greet("Ada"))                  # Hello, Ada!
print(greet("Ada", greeting="Hi"))   # Hi, Ada!
```

The string in triple quotes right under the `def` line is a *docstring*; `help(greet)` displays it.

**Returning more than one value.** A function can return a tuple, and the caller can unpack it:

```python
def min_max(values: list[int]) -> tuple[int, int]:
    """Return the smallest and largest value (a function returning 2 values)."""
    return min(values), max(values)


low, high = min_max([4, 2, 8])   # low is 2, high is 8
```

**Arguments are references.** Python passes a reference to the object, not a copy. If a function changes a list it was given (for example with `values[i] += 1` or `values.append(x)`), the caller sees the change. Assigning a brand new object to the parameter name inside the function does not affect the caller.

```python
def add_one_to_all(values: list[int]) -> None:
    """Lists are passed by reference: changes are seen by the caller."""
    for i in range(len(values)):
        values[i] += 1


data = [1, 2, 3]
add_one_to_all(data)
print(data)   # [2, 3, 4]
```

**Never use a mutable default argument.** Default values are created once, when the `def` runs, not every time the function is called, so a default list is shared between calls. Use `None` as the default instead:

```python
def append_bad(value: int, items: list[int] = []) -> list[int]:  # noqa: B006
    """DON'T do this: the default list is created once and shared."""
    items.append(value)
    return items


def append_good(value: int, items: list[int] | None = None) -> list[int]:
    """Use None as the default and create a new list inside."""
    if items is None:
        items = []
    items.append(value)
    return items


print(append_bad(1), append_bad(2))     # [1, 2] [1, 2]  - surprise!
print(append_good(1), append_good(2))   # [1] [2]
```

**Recursion depth.** Functions can call themselves (recursion is covered in its own chapter). Each call that hasn't finished yet uses some memory on the *call stack*, and Python stops runaway recursion with a `RecursionError` once the depth passes a limit (1000 by default; see `sys.getrecursionlimit()`). `sys.setrecursionlimit()` can raise it, but for deep problems an iterative (loop) version is usually the better fix.

```python
def sum_to(n: int) -> int:
    """Recursive sum 1 + 2 + ... + n (used to show the recursion limit)."""
    if n == 0:
        return 0
    return n + sum_to(n - 1)


print(sum_to(100))      # 5050
# sum_to(100_000)       # RecursionError: maximum recursion depth exceeded
```

## Classes

Classes allow you to create objects in python. There are however some subtle differences in python

In python classes there is a special function that is used to initialize and define the data within the class. So looking at code below, you will notice that the data members are effectively declared in a special function called `__init__`

The function is named init with two underscores before and after the word. The keyword self is the first argument followed by an argument list.

```python
class ClassName:
	def __init__(self, argument_list):
		self.attribute1 = ...   # this is the equivalent of data members
		self.attribute2 = ...   # in c++

	def function1(self, arguments):  # this is the way we define member functions
		...
```

You can create an inherited class in python by passing the base class into the class declaration of the derived class.

```python

class BaseClass:
	def __init__(self, argument_list):
		self.attribute1 = ...
		self.attribute2 = ...

	def function1(self, arguments):
		...

class DerivedClass(BaseClass):
	def __init__(self, argument_list):
		super().__init__(arguments_for_attribute1_and_attribute2)    # notice you don't use self in this call
		self.attribute3 = ...

	def function1(self, arguments):
		... # overrides base class function

	def function2(self, arguments):
		... # new function exclusive to derived class
```

### A complete class example

:::info Added for the Python edition
A runnable version of the templates above, plus the `Node` class pattern used for linked structures.
:::

```python
class Shape:
    def __init__(self, name: str) -> None:
        self.name = name              # data member (attribute)

    def area(self) -> float:          # member function (method)
        return 0.0

    def describe(self) -> str:
        return f"{self.name} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        super().__init__("rectangle")  # notice you don't use self in this call
        self.width = width
        self.height = height

    def area(self) -> float:          # overrides Shape.area
        return self.width * self.height

    def is_square(self) -> bool:      # new method only in Rectangle
        return self.width == self.height


r = Rectangle(3, 4)
print(r.describe())       # rectangle with area 12.00
print(r.is_square())      # False
```

Notice that `describe()` is defined only in `Shape`, but when it calls `self.area()` on a `Rectangle`, the overriding `Rectangle.area` runs. In Python every method behaves like a C++ `virtual` function.

Many data structures in this course (linked lists, trees, graphs) are built from small *node* objects that hold some data and references to other nodes. In Python a variable that refers to an object plays the role that a pointer plays in C/C++, and `None` plays the role of `nullptr`:

```python
class Node:
    """The kind of class used over and over for linked structures."""

    def __init__(self, data: object, next_node: "Node | None" = None) -> None:
        self.data = data
        self.next = next_node

    def __repr__(self) -> str:
        return f"Node({self.data!r})"


head = Node(1, Node(2, Node(3)))   # 1 -> 2 -> 3
current = head
while current is not None:
    print(current.data)            # prints 1, then 2, then 3
    current = current.next
```

There is no `delete` in Python: when nothing refers to an object any more, Python's garbage collector frees its memory automatically. The `__repr__` method controls how the object is shown when printed inside a list or in the interactive shell.

## Python's built-in data structures

:::info Added for the Python edition
A quick map of the ready-made data structures in Python that relate to topics in these notes.
:::

Later chapters explain how to build these structures yourself. In real Python programs you would normally use the built-in versions below, and knowing how they work tells you which one to choose.

| Type / module | What it is | Typical use | Related chapter |
|---|---|---|---|
| `list` | dynamic array | ordered sequence, stack (`append` / `pop`) | Lists (including Stacks and Queues) |
| `tuple` | immutable sequence | fixed groups of values, dictionary keys | |
| `dict` | hash table | look up values by key in $O(1)$ average time | Tables |
| `set` | hash table of keys only | membership tests, removing duplicates | Tables |
| `collections.deque` | double-ended queue | queue: `append` and `popleft` are both $O(1)$ | Lists (Stacks and Queues) |
| `heapq` | functions that treat a list as a binary min-heap | priority queue, "smallest item first" | Heaps |
| `bisect` | binary search on a sorted list | find / insert position in $O(\log n)$ comparisons | Algorithms Analysis, Searching and Sorting |

```python
from collections import deque
import heapq
import bisect

queue = deque([1, 2, 3])
queue.append(4)
print(queue.popleft())        # 1  (O(1), unlike list.pop(0))

heap = [5, 1, 4, 2]
heapq.heapify(heap)
print(heapq.heappop(heap))    # 1  (smallest first)

sorted_list = [1, 3, 5, 7]
bisect.insort(sorted_list, 4)
print(sorted_list)            # [1, 3, 4, 5, 7]
```

All of the examples on this page are collected, with tests, in `code/A-Python/basics.py`.

## Practice questions

:::info Added for the Python edition
Short exercises to check your understanding of this page.
:::

1. What do `17 // 5`, `-17 // 5`, `17 % 5` and `-17 % 5` evaluate to? Check your answers in the Python shell.
2. Without running it, predict the output of `print(False and print("hi"))`. Why is "hi" never printed?
3. `a = [1, 2, 3]; b = a; b.append(4)`. What is `a` now? Rewrite the second statement so that `a` is not changed.
4. Write a function `count_evens(values: list[int]) -> int` that returns how many even numbers are in a list, once with a for loop and once with a while loop.
5. Write a `Stack` class with `push`, `pop`, `peek` and `is_empty` methods that stores its items in a Python list. Which end of the list should be the top of the stack, and why?
6. Explain why `def add(item, items=[])` is a bug, and fix it.
