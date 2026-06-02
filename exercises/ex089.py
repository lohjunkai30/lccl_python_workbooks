"""
Exercise 89: Convert an Integer to Its Ordinal Number

Words like first, second and third are referred to as ordinal numbers. In this exercise,
you will write a function that takes an integer as its only parameter and returns a
string containing the appropriate English ordinal number as its only result. Your
function must handle the integers between 1 and 12 (inclusive). It should return an
empty string if the function is called with an argument outside of this range. Include
a main program that demonstrates your function by displaying each integer from 1
to 12 and its ordinal number. Your main program should only run when your file has
not been imported into another program.
"""


def int_to_ord(dec: int) -> str:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> int_to_ord(1)
    'first'
    >>> int_to_ord(2)
    'second'
    >>> int_to_ord(3)
    'third'
    >>> int_to_ord(4)
    'fourth'
    >>> int_to_ord(5)
    'fifth'
    >>> int_to_ord(6)
    'sixth'
    >>> int_to_ord(7)
    'seventh'
    >>> int_to_ord(8)
    'eighth'
    >>> int_to_ord(9)
    'ninth'
    >>> int_to_ord(10)
    'tenth'
    >>> int_to_ord(11)
    'eleventh'
    >>> int_to_ord(12)
    'twelfth'

    >>> int_to_ord(0)
    ''
    >>> int_to_ord(13)
    ''
    >>> int_to_ord(-1)
    ''
    >>> int_to_ord(100)
    ''

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 89: Convert an Integer to Its Ordinal Number
    ***************************************************************************
    Test or demonstrate your code here

    """
    # TODO: Your code below
    dict1 = {
        1: "first",
        2: "second",
        3: "third",
        4: "fourth",
        5: "fifth",
        6: "sixth",
        7: "seventh",
        8: "eighth",
        9: "ninth",
        10: "tenth",
        11: "eleventh",
        12: "twelvth"
    }
    


if __name__ == "__main__":
    import doctest

    doctests = doctest.testmod()
    print("=" * 75)
    if doctests.failed == 0:
        print("All tests passed!")
    else:
        print(f"{doctests.failed} tests failed!")
    print("=" * 75)

    print("main():")
    main()
