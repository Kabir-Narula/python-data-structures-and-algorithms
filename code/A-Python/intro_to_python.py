"""Check that your Python is new enough for the code in this edition.

Run with: python intro_to_python.py
"""

import sys

MINIMUM = (3, 10)


def version_ok(version: tuple[int, ...] = tuple(sys.version_info[:2])) -> bool:
    """Return True if version is at least MINIMUM."""
    return tuple(version[:2]) >= MINIMUM


if __name__ == "__main__":
    assert version_ok((3, 10))
    assert version_ok((3, 14))
    assert version_ok((4, 0))
    assert not version_ok((3, 9))
    assert not version_ok((2, 7))

    print("Python", sys.version.split()[0])
    if version_ok():
        print("Your Python is new enough for this edition.")
    else:
        print("Please install Python 3.10 or newer.")
    assert version_ok(), "the code in this edition needs Python 3.10+"
