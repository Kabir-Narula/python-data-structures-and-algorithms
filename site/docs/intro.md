---
id: intro
title: "Introduction"
sidebar_position: 0
slug: /
description: "Introduction"
---

# Introduction

:::info About this Python edition

This site is a **Python-only edition** of [Data Structures and Algorithms](https://seneca-ictoer.github.io/data-structures-and-algorithms/) by **Catherine Leung** and **Seneca College**. It is an adaptation of the original notes, which are licensed under the [Creative Commons Attribution 2.5 Canada License](https://creativecommons.org/licenses/by/2.5/ca/). The original author and Seneca College are not responsible for the changes described below.

:::

Data structures and algorithms looks at how data for computer programs can best be represented and processed. This book is a survey of several standard algorithms and data structures. It will also introduce the methodology used to perform a formal analysis of an algorithm so that the reason behind the different implementations can be better understood.

The contents of this book is meant as an introduction to data structures and algorithms. There are many books out there that will do a far better job of formal analysis than this one and go more in depth with different implementations and I highly recommend that you look at other books.

Finally, this book serves as the subject notes for the Data Structures and Algorithms courses at Seneca College (Toronto, Ontario, Canada). As such, there will be many code samples that are completed in class as part of the course work and not included here at this time. This may change in the future.

## What is different in this edition

The original notes show most code in both Python and C++, and a few pages only have C++ code or only describe an algorithm in words. This edition keeps all of the original text, but changes the following:

- **Python only.** Every code sample is in Python. Where the original only had C++ code, it has been rewritten as idiomatic Python, and the explanation around it has been adjusted (for example `nullptr` becomes `None`, manual memory deallocation becomes Python's garbage collection, and templates become duck typing and type hints). Where the original made a C++-specific point that matters (memory, pointers, iterators, stack frames), the Python equivalent is explained instead.
- **Added material is clearly marked.** Complete Python implementations of algorithms that were only described in words, Python-specific notes (such as how the built-in `list`, `dict`, `heapq`, `bisect` and `collections.deque` relate to each topic), complexity summaries and practice questions have been added. Every new section starts with a blue info box titled **"Added for the Python edition"**, so you can always tell new material apart from the original notes. Code that was simply translated from C++ to Python is not marked this way.
- **Runnable, tested code.** The full implementation for each topic is in the `code/` folder of this project, organized by chapter (for example `code/B-Algorithms-Analysis/linear_search.py`). Each file has type hints, docstrings and a test block, so you can run it with `python <file>.py` and experiment with it. The code on each page is the same as, or an excerpt of, the tested file.
- Small typos and formatting problems from the original have been fixed. All code targets Python 3.10 or newer.

## PDF version of these notes:

A pdf version of the **original** notes (with code in both C++ and Python) can be found here:

[https://seneca-ictoer.github.io/data-structures-and-algorithms/pdf/data-structures-and-algorithms.pdf](https://seneca-ictoer.github.io/data-structures-and-algorithms/pdf/data-structures-and-algorithms.pdf)

This Python edition does not have its own PDF.

## Copyright

© Copyright 2022 Catherine Leung and Seneca College

## Documentation

Except where otherwise noted, all documentation on this site is © Copyright 2022 Catherine Leung and Seneca College and may be used in accordance with the Creative Commons License, Attribution 2.5. This copyleft license allows you to copy, modify, and redistribute modifications of all or some of the pages as long as you

1. include the license with all copies or redistributions

## Creative Commons License

This Web Site by Catherine Leung and Seneca College is licensed under a Creative Commons Attribution 2.5 Canada License.

The license text is available at [https://creativecommons.org/licenses/by/2.5/ca/](https://creativecommons.org/licenses/by/2.5/ca/). This Python edition is a modified version of the original site and is shared under the same license. Original site: [https://seneca-ictoer.github.io/data-structures-and-algorithms/](https://seneca-ictoer.github.io/data-structures-and-algorithms/).

## PDF Generator

The pdf version of these notes were created using pdf-prince plugin and Prince 14 which is available here: [http://www.princexml.com/](http://www.princexml.com/)
