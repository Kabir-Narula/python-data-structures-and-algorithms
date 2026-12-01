---
id: intro-to-tables
title: "Tables"
sidebar_position: 30
description: "An introduction to tables"
---

# Tables

A Table is an ***unordered collection of records***. Each record consists of a key-value pair. Within the same table, keys are unique. That is only one record in the table may have a certain key. Values do not have to be unique.

## Table operations

A table supports a subset of the following operators (though sometimes it may be combined in design)

- initialize - Table is initialized to an empty table
- isEmpty - tests if table is empty
- isFull - tests if table is full
- insert - add a new item with key :value  to the table
- delete - given a key remove the record with a matching key
- update - given a key :value  pair change the record in table with matching key to the value
- find - given a key find the record
- enumerate - process/list/count all items in the table

## Tables in Python

:::info Added for the Python edition
This section shows how the table operations map onto Python's built-in `dict`.
:::

Python's built-in `dict` is a table: it stores key-value records, each key appears at most once, and values may repeat. Internally a `dict` is a hash table, which is the data structure the rest of this chapter builds up to.

| Table operation | Python `dict` | Average run time |
|---|---|---|
| initialize | `t = {}` or `t = dict()` | O(1) |
| isEmpty | `not t` or `len(t) == 0` | O(1) |
| isFull | not needed: a `dict` grows automatically | - |
| insert | `t[key] = value` | O(1) |
| delete | `del t[key]` (raises `KeyError` if missing) or `t.pop(key, None)` | O(1) |
| update | `t[key] = value` (same syntax as insert) | O(1) |
| find | `t[key]` (raises `KeyError`), `t.get(key)` (returns `None`), `key in t` | O(1) |
| enumerate | `for key, value in t.items():`, `len(t)` | O(n) |

```python
# initialize
phone_book = {}
assert not phone_book                       # isEmpty

# insert
phone_book["Alice"] = "416-555-0199"
phone_book["Bob"] = "647-555-2381"
phone_book["Carol"] = "416-555-7710"

# update (same syntax as insert: the key already exists)
phone_book["Bob"] = "647-555-0000"

# find
print(phone_book["Alice"])                  # 416-555-0199
print(phone_book.get("Dave"))               # None (no KeyError)
print("Carol" in phone_book)                # True

# delete
del phone_book["Carol"]
print(phone_book.pop("Dave", None))         # None: pop with a default never raises

# enumerate
for name, number in phone_book.items():
    print(name, number)
print(len(phone_book))                      # 2
```

Output:

```text
416-555-0199
None
True
None
Alice 416-555-0199
Bob 647-555-0000
2
```

A few Python-specific points:

- Keys must be **hashable**: numbers, strings and tuples of hashable values work; lists, sets and dicts do not (trying to use one raises `TypeError`). The Hash Tables page explains why.
- Since Python 3.7 a `dict` remembers the order in which keys were inserted. That is a feature of Python's implementation. The table ADT itself is still an unordered collection, so don't rely on order when you are designing or analysing a table.
- The full, tested example is in `code/F-Tables/table_with_dict.py`.
