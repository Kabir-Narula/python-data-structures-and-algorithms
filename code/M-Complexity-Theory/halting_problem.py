"""Why no program can decide the halting problem (a runnable sketch).

Suppose someone hands us a function ``halts(program)`` that claims to
return True if calling ``program()`` would eventually finish and False if
it would run forever. From it we build ``infinite_check``, which does the
opposite of whatever ``halts`` predicts about it. Whatever ``halts`` says
about ``infinite_check``, it is wrong, so a correct ``halts`` cannot exist.
"""
from __future__ import annotations

import threading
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


def finishes_within(program: Program, seconds: float) -> bool:
    """Run program in a background thread; True if it ends in time."""
    worker = threading.Thread(target=program, daemon=True)
    worker.start()
    worker.join(seconds)
    return not worker.is_alive()


if __name__ == "__main__":
    # Candidate 1 always answers "it halts".
    def always_yes(program: Program) -> bool:
        return True

    prog = make_infinite_check(always_yes)
    assert always_yes(prog) is True
    assert not finishes_within(prog, 0.2)   # ...but it does not halt: wrong

    # Candidate 2 always answers "it runs forever".
    def always_no(program: Program) -> bool:
        return False

    prog = make_infinite_check(always_no)
    assert always_no(prog) is False
    assert finishes_within(prog, 2.0)       # ...but it halts at once: wrong

    print("both candidate halting checkers were fooled")
