---
id: intro-to-python
title: "Intro to Python"
sidebar_position: 1
description: "A brief introduction to Python"
---

# Intro to Python

This course will introduce you to the Python programming language. Python is a high level programming language that is growing in popularity. As such, it is useful to know python. There are many versions of pythons. For our purposes, we will be using python version 3.8

:::info Added for the Python edition
The code in this edition uses a few newer features (such as the `match` statement and type hints like `int | None`), so it needs **Python 3.10 or newer**. It has been tested with Python 3.14.
:::

## Local installation

Read the first chapter in this book and get python installed on your computer based on your system. This book is available online from Seneca Library:

[https://senecacollege.primo.exlibrisgroup.com/permalink/01SENC\_INST/iq0dqm/alma997269205503226](https://senecacollege.primo.exlibrisgroup.com/permalink/01SENC_INST/iq0dqm/alma997269205503226)

For some assignments/labs we will make use of github's codespace which will run a virtual machine in the browser. No setup will be needed for you when you make use of codespace. All you will need is a modern web browser. You may wish to have a way to run code spaces anyways.

## Checking your installation

:::info Added for the Python edition
How to confirm which Python you have and run the example files from this edition.
:::

If you are not using the Seneca Library book, the official downloads are at [python.org/downloads](https://www.python.org/downloads/). On Windows, tick "Add python.exe to PATH" during installation. On macOS and Linux the command is often `python3` instead of `python`.

Open a terminal (Command Prompt, PowerShell or Terminal) and type:

```text
python --version
```

You should see something like `Python 3.14.0`. If the number after `3.` is smaller than 10, install a newer version.

You can also check the version from inside Python. This is the file `code/A-Python/intro_to_python.py`:

```python
import sys

MINIMUM = (3, 10)


def version_ok(version: tuple[int, ...] = tuple(sys.version_info[:2])) -> bool:
    """Return True if version is at least MINIMUM."""
    return tuple(version[:2]) >= MINIMUM


if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    if version_ok():
        print("Your Python is new enough for this edition.")
    else:
        print("Please install Python 3.10 or newer.")
```

## Running the code in this edition

:::info Added for the Python edition
Three ways to run Python code while you work through these notes.
:::

1. **The interactive shell.** Type `python` with no file name. You get a `>>>` prompt where each line runs as soon as you press Enter. This is great for trying a single expression. Type `exit()` to leave.
2. **Running a file.** Save your code in a file ending in `.py` and run `python my_file.py`. Every runnable example from this edition is in the `code/` folder, grouped by chapter, for example `python code/B-Algorithms-Analysis/linear_search.py`. Each file ends with a block that starts with `if __name__ == "__main__":`. That block only runs when you run the file directly (not when another file imports it), and it contains `assert` statements that test the code. If an `assert` fails, Python stops with an `AssertionError`.
3. **Running a file, then exploring it.** `python -i my_file.py` runs the file and then leaves you in the interactive shell with all of its functions and variables available, so you can call them yourself.

A good editor (such as VS Code with the Python extension, or PyCharm) will also run files, show type-hint mistakes and let you step through code with a debugger, which is very helpful for understanding data structures.
