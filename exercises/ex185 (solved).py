"""
Exercise 185: Run-Length Decoding

Run-length encoding is a simple data compression technique that can be effective
when repeated values occur at adjacent positions within a list. Compression
is achieved by replacing groups of repeated values with one copy of the value,
followed by the number of times that it should be repeated. For example, the list ["A",
"A","A","A","A","A","A","A","A","A","A","A","B","B",
"B", "B", "A", "A", "A", "A", "A", "A", "B"] would be compressed as
["A", 12, "B", 4, "A", 6, "B", 1]. Decompression is performed by replicating
each value in the list the number of times indicated.
"""


def decompress(a):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> decompress([])
    ''

    >>> decompress(["A", 10, "B", 4])
    'AAAAAAAAAABBBB'

    >>> decompress(["A", 5, "C", 2, "D", 1])
    'AAAAACCD'

    """
    # TODO: Your code below
    if not a:
        return ""
    return a[0]*a[1] + decompress(a[2:])


def main():
    r"""
    ***************************************************************************
    Exercise 185: Run-Length Decoding
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    list_of_char = list(input())
    print(decompress(list_of_char))


if __name__ == "__main__":
    import doctest

    doctests = doctest.testmod()
    print("=" * 75)
    if doctests.failed == 0:
        print("All tests passed!")
    else:
        print(f"{doctests.failed} test(s) failed!")
    print("=" * 75)

    print("main():")
    main()
