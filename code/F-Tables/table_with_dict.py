"""The table operations from the notes, done with Python's built-in dict."""

if __name__ == "__main__":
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

    assert phone_book == {"Alice": "416-555-0199", "Bob": "647-555-0000"}
    assert "Carol" not in phone_book and len(phone_book) == 2
    try:
        phone_book["Dave"]
        raise AssertionError("expected KeyError")
    except KeyError:
        pass
    try:
        {[1, 2]: "lists are mutable"}
        raise AssertionError("expected TypeError")
    except TypeError:
        pass                                    # keys must be hashable
    print("table_with_dict.py: all tests passed")
