"""
Exercise 88: Median of Three Values

Write a function that takes three numbers as parameters, and returns the median value
of those parameters as its result. Include a main program that reads three values from
the user and displays their median.

Hint: The median value is the middle of the three values when they are sorted
into ascending order. It can be found using if statements, or with a little bit of
mathematical creativity.

"""


def get_median(n1: float, n2: float, n3: float) -> float:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> get_median(3, 1, 2)
    2
    >>> get_median(1, 2, 3)
    2
    >>> get_median(5, 5, 5)
    5
    >>> get_median(10, -1, 4)
    4
    >>> get_median(-2, -1, -3)
    -2

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 88: Median of Three Values
    ***************************************************************************
    Test or demonstrate your code here

    """
    # TODO: Your code below
    ...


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
