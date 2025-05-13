"""
Exercise 94: Is It a Valid Triangle?

Determine if three lengths can form a triangle.

If any one length is greater than or equal to the sum of the other two, then the lengths
cannot be used to form a triangle. If any of the lengths are less than or equal to 0,
the function should return False. Otherwise, it should return True if the lengths can
form a triangle.

Write a program that reads 3 lengths from the user and demonstrates the behavior
of the function.
"""


def is_valid_triangle(side1: float, side2: float, side3: float) -> float:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> is_valid_triangle(6, 6, 6)
    True

    >>> is_valid_triangle(3, 4, 5)
    True

    >>> is_valid_triangle(6, 2, 2)
    False

    >>> is_valid_triangle(0, 5, 5)
    False

    >>> is_valid_triangle(-1, 4, 5)
    False

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 94: Is It a Valid Triangle?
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
