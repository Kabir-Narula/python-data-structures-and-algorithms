"""Runnable versions of the examples on "The Basics" page.

Every example from the page is reproduced here with asserts that check the
results described in the notes. Run with: python basics.py
"""

import contextlib
import copy
import io
import sys
from collections import deque


def captured_output(func) -> str:
    """Run func() and return everything it printed."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        func()
    return buffer.getvalue()


# ---- Numbers and expressions ----------------------------------------------

def numbers_demo() -> None:
    x = 5
    y = 5.0
    assert type(x) is int and type(y) is float
    assert 14 / 5 == 2.8           # / always gives a float
    assert 14 // 5 == 2            # // is integer (floor) division
    assert -14 // 5 == -3          # floor, not truncation toward zero
    assert -9 % 5 == 1             # result has the sign of the divisor
    assert 2 ** 10 == 1024
    assert 1_000_000_000 == 10**9
    assert 2 ** 100 == 1267650600228229401496703205376   # ints never overflow


# ---- Selection --------------------------------------------------------------

def indentation_demo() -> str:
    """The Python version of the C 'bananas/oranges' example."""
    def only_first_indented() -> None:
        x = 5
        if x == 3:
            print("bananas")
        print("oranges")             # not indented: not part of the if

    def both_indented() -> None:
        x = 5
        if x == 3:
            print("bananas")
            print("oranges")         # indented: part of the if

    first = captured_output(only_first_indented)
    second = captured_output(both_indented)
    assert first == "oranges\n"
    assert second == ""
    return first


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


def boolean_demo() -> None:
    assert "apple" < "banana"
    assert "Banana" < "apple"            # "B" comes before "a"
    for falsy in (0, 0.0, "", [], {}, set(), None):
        assert not falsy
    for truthy in (1, -1, 0.5, "0", [0], {"a": 1}):
        assert truthy


def truthy() -> bool:
    print("it's true!")
    return True


def falsey() -> bool:
    print("it's false!")
    return False


def lazy_evaluation_demo() -> str:
    def run() -> None:
        print("true or false result: ")
        truthy() or falsey()

        print("\nfalse or true result: ")
        falsey() or truthy()

        print("\ntrue and false result: ")
        truthy() and falsey()

        print("\nfalse and true result: ")
        falsey() and truthy()

    output = captured_output(run)
    expected = (
        "true or false result: \nit's true!\n"
        "\nfalse or true result: \nit's false!\nit's true!\n"
        "\ntrue and false result: \nit's true!\nit's false!\n"
        "\nfalse and true result: \nit's false!\n"
    )
    assert output == expected
    return output


# ---- Lists and dictionaries -------------------------------------------------

def list_demo() -> None:
    my_list = [1, 2, "hello", "world", 1.5]
    assert my_list[3] == "world"
    assert my_list[-1] == 1.5               # negative index counts from end

    list1 = [1, 2, 3, 4]
    list2 = list1
    list2[1] = 50
    assert list1 == [1, 50, 3, 4]
    assert list1 is list2

    # copying
    original = [[1, 2], [3, 4]]
    shallow = original.copy()               # same as original[:] or list(original)
    deep = copy.deepcopy(original)
    shallow[0].append(99)
    assert original[0] == [1, 2, 99]        # inner lists are shared
    assert deep[0] == [1, 2]                # deep copy is independent
    assert shallow is not original

    # the [[0] * 3] * 3 trap
    grid = [[0] * 3] * 3
    grid[0][0] = 1
    assert grid == [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
    grid = [[0] * 3 for _ in range(3)]
    grid[0][0] = 1
    assert grid == [[1, 0, 0], [0, 0, 0], [0, 0, 0]]

    numbers = [5, 4, 3]
    numbers.append(2)
    assert numbers == [5, 4, 3, 2] and len(numbers) == 4
    assert numbers.pop() == 2
    assert numbers[0:2] == [5, 4]


def dict_demo() -> None:
    my_dictionary = {"key1": 5, "key2": 6, 7: 15}
    assert my_dictionary["key1"] == 5
    assert my_dictionary[7] == 15

    my_dictionary = {"key1": 5, "key2": 6}
    my_dictionary["key3"] = 7
    assert my_dictionary["key3"] == 7
    assert "key2" in my_dictionary
    assert my_dictionary.get("missing", 0) == 0


# ---- Iteration --------------------------------------------------------------

def loops_demo() -> None:
    start, end = 2, 6
    with_for = []
    for variable in range(start, end):
        with_for.append(variable)

    with_while = []
    variable = start
    while variable < end:
        with_while.append(variable)
        variable += 1
    assert with_for == with_while == [2, 3, 4, 5]

    assert list(range(5)) == [0, 1, 2, 3, 4]
    assert list(range(10, 0, -3)) == [10, 7, 4, 1]

    # changing the loop variable does not affect the next iteration
    seen = []
    for i in range(3):
        seen.append(i)
        i = 100
    assert seen == [0, 1, 2]

    my_list = [5, 4, 3, 2, 1]
    assert captured_output(lambda: [print(number) for number in my_list]) \
        == "5\n4\n3\n2\n1\n"

    def count_up() -> None:
        i = 1
        while i < 10:
            print(i)
            i += 1
    assert captured_output(count_up).split() == [str(k) for k in range(1, 10)]

    pairs = list(enumerate(["a", "b"]))
    assert pairs == [(0, "a"), (1, "b")]


# ---- Functions --------------------------------------------------------------

def min_max(values: list[int]) -> tuple[int, int]:
    """Return the smallest and largest value (a function returning 2 values)."""
    return min(values), max(values)


def greet(name: str, greeting: str = "Hello") -> str:
    """Default argument example."""
    return f"{greeting}, {name}!"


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


def add_one_to_all(values: list[int]) -> None:
    """Lists are passed by reference: changes are seen by the caller."""
    for i in range(len(values)):
        values[i] += 1


def sum_to(n: int) -> int:
    """Recursive sum 1 + 2 + ... + n (used to show the recursion limit)."""
    if n == 0:
        return 0
    return n + sum_to(n - 1)


def functions_demo() -> None:
    assert min_max([3, 9, 1]) == (1, 9)
    low, high = min_max([4, 2, 8])
    assert (low, high) == (2, 8)
    assert greet("Ada") == "Hello, Ada!"
    assert greet("Ada", greeting="Hi") == "Hi, Ada!"

    assert append_bad(1) == [1]
    assert append_bad(2) == [1, 2]        # surprise!
    assert append_good(1) == [1]
    assert append_good(2) == [2]

    data = [1, 2, 3]
    add_one_to_all(data)
    assert data == [2, 3, 4]

    assert sum_to(100) == 5050
    limit = sys.getrecursionlimit()
    assert limit >= 1000
    try:
        sum_to(limit + 1000)
    except RecursionError:
        pass
    else:
        raise AssertionError("expected RecursionError")


# ---- Classes ----------------------------------------------------------------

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


class Node:
    """The kind of class used over and over for linked structures."""

    def __init__(self, data: object, next_node: "Node | None" = None) -> None:
        self.data = data
        self.next = next_node

    def __repr__(self) -> str:
        return f"Node({self.data!r})"


def classes_demo() -> None:
    s = Shape("blob")
    r = Rectangle(3, 4)
    assert s.describe() == "blob with area 0.00"
    assert r.describe() == "rectangle with area 12.00"
    assert isinstance(r, Shape)
    assert not r.is_square() and Rectangle(2, 2).is_square()

    head = Node(1, Node(2, Node(3)))
    values = []
    current = head
    while current is not None:
        values.append(current.data)
        current = current.next
    assert values == [1, 2, 3]
    assert repr(head) == "Node(1)"


# ---- Built-in data structures -----------------------------------------------

def builtins_demo() -> None:
    import bisect
    import heapq

    queue = deque([1, 2, 3])
    queue.append(4)
    assert queue.popleft() == 1             # O(1), unlike list.pop(0)
    assert list(queue) == [2, 3, 4]

    heap = [5, 1, 4, 2]
    heapq.heapify(heap)
    assert heapq.heappop(heap) == 1         # smallest first
    assert heapq.heappop(heap) == 2

    sorted_list = [1, 3, 5, 7]
    bisect.insort(sorted_list, 4)
    assert sorted_list == [1, 3, 4, 5, 7]
    assert bisect.bisect_left(sorted_list, 5) == 3

    unique = {3, 1, 3, 2}
    assert unique == {1, 2, 3} and 2 in unique

    point = (3, 4)
    x, y = point
    assert (x, y) == (3, 4)


if __name__ == "__main__":
    numbers_demo()
    print(indentation_demo(), end="")
    assert describe("go north") == "going north"
    assert describe("look") == "looking around"
    assert describe("exit") == "bye"
    assert describe("dance") == "unknown command"
    assert describe("") == "unknown command"
    boolean_demo()
    print(lazy_evaluation_demo())
    list_demo()
    dict_demo()
    loops_demo()
    functions_demo()
    classes_demo()
    builtins_demo()
    print("all basics tests passed")
