---
id: intro-to-recursion
title: "Recursion"
sidebar_position: 10
description: "An introduction to recursion"
---

# Recursion

## Introduction

Recursion is one of those things that some of you may or may not have heard of / attempted. This section of the notes will introduce to you what it is if you do not already know and how it works. Some of this will be review some will not. Take your time to try and understand this process.

It is important to know at least a little recursion because some algorithms are most easily written recursively. The text book sometimes only provide the recursive version of an algorithm so in order for you to understand it, you will need to understand how recursion works.

## The Run-time Stack

The run-time stack is basically the way your programs store and handle your local variables. Think of the run-time stack as a stack of plates. With each function call, a new "plate" is placed onto the stacks. local variables and parameters are placed onto this plate. Variables from the calling function are no longer accessible (because they are on the plate below). When a function terminates, the local variables and parameters are removed from the stack. Control is then given back to the calling function. Understanding the workings of the run-time stack is key to understanding how and why recursion works.

## The Run-time Stack in Python

:::info Added for the Python edition
This section explains how the run-time stack shows up when you write Python.
:::

In Python, each "plate" is called a **frame** (or stack frame). Every time a function is called, Python creates a new frame that holds that call's parameters and local variables, plus a record of which line to return to when the call finishes. Some things to keep in mind:

- **Every call gets its own frame**, even when a function calls itself. Two calls to the same function have completely separate local variables. This is exactly what makes recursion possible.
- **Global and module-level names live outside the frames.** Only local variables and parameters are "on the plate". A function can still read global variables (and change them if it uses the `global` statement), but it cannot see the local variables of the function that called it.
- **Python objects are not stored inside the frame.** Python variables are references (names) that refer to objects. The frame holds the names; the objects themselves (lists, strings, etc.) live elsewhere in memory and are cleaned up by Python's garbage collector once nothing refers to them. So when a frame is popped, its local *names* disappear, and any object that is no longer referenced by anything else gets freed automatically. If a function returns an object, the caller receives a reference to it, so the object survives.
- **You can see the stack when something goes wrong.** A traceback printed after an exception is a listing of the frames that were on the stack at the moment of the error, from the oldest call (at the top of the traceback) to the most recent one (at the bottom).
- **The stack has a limit.** Python stops a program that piles too many frames onto the stack and raises a `RecursionError`. The default limit is 1000 frames (see `sys.getrecursionlimit()`). We will look at this again in [How Does Recursion Work?](./how-does-recursion-work.md) and [Drawbacks of Recursion and Caution](./drawbacks-of-recursion.md).

The Python standard library also has tools to inspect frames directly, such as the `traceback` and `inspect` modules. You won't need them in this course, but they can help you see the run-time stack in action.
