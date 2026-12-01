"""Bubble sort, selection sort and insertion sort.

Accompanies the "Simple Sorts" page. The three main functions are the ones from
the original notes (with type hints added). ``bubble_sort_early_exit`` and the
``is_stable`` helper were added for the Python edition. All functions sort the
list in place and return None, just like ``list.sort()``.
"""

import random


def bubble_sort(my_list: list) -> None:
    n = len(my_list)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if my_list[j] > my_list[j + 1]:
                my_list[j], my_list[j + 1] = my_list[j + 1], my_list[j]


def bubble_sort_early_exit(my_list: list) -> None:
    """Bubble sort that stops as soon as a full pass makes no swaps.

    On an already sorted list this does only one pass: O(n) comparisons.
    """
    n = len(my_list)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if my_list[j] > my_list[j + 1]:
                my_list[j], my_list[j + 1] = my_list[j + 1], my_list[j]
                swapped = True
        if not swapped:      # no swaps means every pair is in order
            break


def selection_sort(my_list: list) -> None:

    n = len(my_list)
    for i in range(n - 1):
        min_idx = i  # record the index of the smallest value,
                     # initialized with where the smallest value may be found
        for j in range(i + 1, n):              # go through list,
            if my_list[j] < my_list[min_idx]:  # and every time we find a smaller value,
                min_idx = j                    # record its index (note how nothing has moved at this point.)

        if min_idx != i:
            my_list[min_idx], my_list[i] = my_list[i], my_list[min_idx]


def insertion_sort(my_list: list) -> None:
    for i in range(1, len(my_list)):
        curr = my_list[i]  # store the first number in the unsorted part of
                           # of array into curr
        j = i
        while j > 0 and my_list[j - 1] > curr:       # this loop shifts value within sorted part of array
            my_list[j] = my_list[j - 1]              # to open a spot for curr
            j -= 1
        my_list[j] = curr


class Card:
    """A value with a label, used to check whether a sort is stable.

    Cards compare only by ``value``; the ``label`` lets us see whether cards
    with equal values kept their original relative order.
    """

    def __init__(self, value: int, label: str) -> None:
        self.value = value
        self.label = label

    def __lt__(self, other: "Card") -> bool:
        return self.value < other.value

    def __gt__(self, other: "Card") -> bool:
        return self.value > other.value

    def __repr__(self) -> str:
        return f"{self.value}{self.label}"


def is_stable(sort_function) -> bool:
    """Return True if sort_function kept equal cards in their original order."""
    cards = [Card(2, "a"), Card(1, "a"), Card(2, "b"), Card(1, "b"), Card(2, "c")]
    sort_function(cards)
    return [repr(c) for c in cards] == ["1a", "1b", "2a", "2b", "2c"]


SORTS = [bubble_sort, bubble_sort_early_exit, selection_sort, insertion_sort]

if __name__ == "__main__":
    example = [5, 2, 9, 1, 5, 6]
    insertion_sort(example)
    print(example)                       # [1, 2, 5, 5, 6, 9]

    rng = random.Random(2026)
    test_cases = [
        [],
        [1],
        [2, 1],
        [1, 2, 3, 4, 5],                 # already sorted
        [5, 4, 3, 2, 1],                 # reverse sorted
        [3, 3, 3, 3],                    # all equal
        [4, -1, 0, -7, 4, 2],            # negatives and duplicates
        [rng.randint(-100, 100) for _ in range(300)],
        ["pear", "apple", "fig", "banana"],
        [3.5, -2.25, 0.0, 1e9],
    ]
    for sort in SORTS:
        for case in test_cases:
            data = list(case)
            sort(data)
            assert data == sorted(case), (sort.__name__, case)

    # stability: bubble and insertion sort are stable, selection sort is not
    assert is_stable(bubble_sort)
    assert is_stable(bubble_sort_early_exit)
    assert is_stable(insertion_sort)
    assert not is_stable(selection_sort)

    print("All simple sort tests passed.")
