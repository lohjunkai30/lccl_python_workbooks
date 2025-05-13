"""
Exercise 85: Compute the Hypotenuse (23 Lines)

Write a function that takes the lengths of the two shorter sides of a right triangle as
its parameters. Return the hypotenuse of the triangle, computed using Pythagorean
theorem, as the function’s result. Include a main program that reads the lengths of
the shorter sides of a right triangle from the user, uses your function to compute the
length of the hypotenuse, and displays the result.
"""

import math


def calculate_hypotenuse(base: float, height: float) -> float:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> calculate_hypotenuse(3, 4)
    5.0
    >>> calculate_hypotenuse(5, 12)
    13.0
    >>> calculate_hypotenuse(8, 15)
    17.0

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 85: Compute the Hypotenuse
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
