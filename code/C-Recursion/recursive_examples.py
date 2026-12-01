"""More recursive functions written with the base case / recursive case recipe.

Accompanies the "Writing Recursive Functions" page.
"""


def sum_list(values: list[int], start: int = 0) -> int:
    """Return the sum of values[start:].

    Base case: an empty piece of the list sums to 0.
    Recursive case: first value + sum of the rest.
    The ``start`` index avoids copying the list with slicing on every call.
    """
    if start >= len(values):
        return 0
    return values[start] + sum_list(values, start + 1)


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


def reverse_string(s: str) -> str:
    """Return s reversed.

    Base case: a string of length 0 or 1 is its own reverse.
    Recursive case: reverse of the rest, followed by the first character.
    """
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]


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


def count_digits(n: int) -> int:
    """Return the number of decimal digits in a non-negative integer n."""
    if n < 0:
        raise ValueError("n must be >= 0")
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)


if __name__ == "__main__":
    print(sum_list([3, 1, 4, 1, 5]))     # 14
    print(power(2, 10))                  # 1024
    print(reverse_string("recursion"))   # noisrucer
    print(is_palindrome("racecar"))      # True
    print(count_digits(2026))            # 4

    assert sum_list([]) == 0
    assert sum_list([7]) == 7
    assert sum_list([3, 1, 4, 1, 5]) == 14
    assert sum_list(list(range(500))) == sum(range(500))

    assert power(2, 0) == 1
    assert power(2, 1) == 2
    assert power(2, 10) == 1024
    assert power(3, 13) == 3 ** 13
    assert power(0, 0) == 1
    assert power(2, 1000) == 2 ** 1000
    try:
        power(2, -1)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")

    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    assert reverse_string("recursion") == "noisrucer"

    assert is_palindrome("")
    assert is_palindrome("a")
    assert is_palindrome("abba")
    assert is_palindrome("racecar")
    assert not is_palindrome("ab")
    assert not is_palindrome("abca")

    assert count_digits(0) == 1
    assert count_digits(9) == 1
    assert count_digits(10) == 2
    assert count_digits(2026) == 4
    assert count_digits(10 ** 50) == 51

    print("All recursive example tests passed.")
