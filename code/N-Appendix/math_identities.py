"""Checking the identities from the Mathematics Review appendix with Python.

Each check compares the "long way" (a loop, like sigma notation) with the
closed-form formula. math.isclose is used for floating point results,
because values such as math.log2(10) cannot be stored exactly.
"""
from __future__ import annotations

import math
from fractions import Fraction


def T(n: int) -> int:
    """T(n) = n^2 + n + 2"""
    return n ** 2 + n + 2


def sigma(f, start, stop):
    """Sum of f(i) for i = start .. stop inclusive."""
    total = 0
    for i in range(start, stop + 1):
        total += f(i)
    return total


def count_inner_steps(n: int) -> int:
    steps = 0
    for i in range(1, n + 1):
        for j in range(i):    # runs i times
            steps += 1
    return steps


if __name__ == "__main__":
    # The examples printed on the page.
    print(T(5))  # 32
    print(sigma(lambda i: i, 1, 5))  # 15
    print(sum(range(1, 6)))          # 15, the same thing using the built-in sum
    print(math.log2(1024))                 # 10.0
    print(math.log(1000, 10))              # 2.9999999999999996 (floating point!)
    print(math.log10(1000))                # 3.0
    print((1_000_000).bit_length() - 1)    # 19, because 2**19 <= 1,000,000 < 2**20
    print(count_inner_steps(10))  # 55, which is 10 * 11 // 2

    # Shorthands: ceiling, floor, absolute value.
    assert math.ceil(2.3) == 3 and math.floor(2.9) == 2 and abs(-4) == 4
    # Careful: int() truncates toward zero, floor() rounds down.
    assert int(-2.5) == -2 and math.floor(-2.5) == -3
    assert 3 * 4 == 12 and math.isclose(0.1 + 0.2, 0.3) and 0.1 + 0.2 != 0.3
    # Integer floor / ceiling of a / b without floating point.
    for a in range(-20, 21):
        for b in (1, 2, 3, 7):
            assert a // b == math.floor(a / b)
            assert -(-a // b) == math.ceil(a / b)
    # ** is power; ^ is bitwise XOR.
    assert 5 ** 2 == 25 and 5 ^ 2 == 7

    # Functions.
    assert T(5) == 32

    # Sigma notation example: 1 + 2 + 3 + 4 + 5.
    assert sigma(lambda i: i, 1, 5) == 15 == sum(range(1, 6))

    # Exponents (checked over a range of small integers).
    for x in range(1, 6):
        for a in range(0, 6):
            for b in range(0, 6):
                assert x ** a * x ** b == x ** (a + b)
                assert Fraction(x ** a, x ** b) == Fraction(x) ** (a - b)
                assert (x ** a) ** b == x ** (a * b)
            assert 2 ** a + 2 ** a == 2 * 2 ** a == 2 ** (a + 1)
            assert x ** a + x ** a == 2 * x ** a
            if x > 2 and a > 0:
                assert 2 * x ** a != x ** (2 * a)
    # "not equal in general": the one positive-integer exception is 2^1 + 2^1 = 2^2
    assert 2 * 2 ** 1 == 2 ** 2

    # Logarithms (log means log base 2).
    for a in (1, 2, 3, 10, 1000, 2 ** 20):
        assert 2 ** math.log2(a) == a or math.isclose(2 ** math.log2(a), a)
        for b in (2, 3, 10):
            assert math.isclose(math.log(a, b), math.log2(a) / math.log2(b))
            assert math.isclose(math.log2(a * b), math.log2(a) + math.log2(b))
            assert math.isclose(math.log2(a / b), math.log2(a) - math.log2(b))
            assert math.isclose(math.log2(a ** b), b * math.log2(a))
    assert all(math.log2(x) < x for x in (0.001, 0.5, 1, 2, 3, 100, 10 ** 9))
    assert math.log2(1) == 0 and math.log2(2) == 1
    assert math.log2(1024) == 10.0 and math.log10(1000) == 3.0
    assert math.isclose(math.log(1000, 10), 3)   # may print 2.9999999999999996
    assert (1_000_000).bit_length() - 1 == 19
    # Integer log2 without floating point: bit_length() - 1 = floor(log2 n).
    assert all((n.bit_length() - 1) == math.floor(math.log2(n))
               for n in range(1, 5000))

    # Series.
    for n in range(0, 40):
        c = 7
        f = lambda i: i * i + 1
        assert sigma(lambda i: c * f(i), 0, n) == c * sigma(f, 0, n)
        assert sigma(lambda i: 2 ** i, 0, n) == 2 ** (n + 1) - 1
        for a in (3, 5, 10):
            assert sigma(lambda i: a ** i, 0, n) == (a ** (n + 1) - 1) // (a - 1)
        # The bound holds for 0 < a < 1 (geometric series).
        for a in (Fraction(1, 2), Fraction(1, 3), Fraction(9, 10)):
            assert sigma(lambda i: a ** i, 0, n) <= 1 / (1 - a)
        assert sigma(lambda i: i, 1, n) == n * (n + 1) // 2
        assert sigma(lambda i: i * i, 1, n) == n * (n + 1) * (2 * n + 1) // 6
        assert sigma(lambda i: T(n), 1, n) == n * T(n)  # term ignores i
        for n0 in range(1, n + 1):
            assert sigma(f, n0, n) == sigma(f, 1, n) - sigma(f, 1, n0 - 1)

    # Nested loop step count is the sum 1 + 2 + ... + n.
    assert count_inner_steps(10) == 55 == 10 * 11 // 2
    assert all(count_inner_steps(n) == n * (n + 1) // 2 for n in range(50))
    # Shrinking work: n + n/2 + n/4 + ... <= 2n.
    assert all(sum(n // 2 ** k for k in range(64)) <= 2 * n for n in range(1000))

    # Answers to the practice questions on the page.
    assert math.floor(math.log2(1000)) == 9 and math.ceil(math.log2(1000)) == 10
    for n in (1, 2, 5, 100):
        assert math.isclose(math.log2(8 * n ** 3), 3 + 3 * math.log2(n))
    assert sigma(lambda i: i, 1, 100) == 5050
    assert sigma(lambda i: i, 51, 100) == 3775
    assert sigma(lambda i: 3 ** i, 0, 10) == (3 ** 11 - 1) // 2 == 88573
    assert (lambda n: 3 * n ** 2 + 2 * n)(4) == 56
    assert int(-3.7) == -3 and math.floor(-3.7) == -4

    print("all identities verified")
