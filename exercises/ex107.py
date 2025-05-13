"""
Exercise 107: Reduce a Fraction to Lowest Terms

Write a function that takes two positive integers that represent the numerator and
denominator of a fraction as its only parameters. The body of the function should
reduce the fraction to lowest terms and then return both the numerator and denom-
inator of the reduced fraction as its result. For example, if the parameters passed
to the function are 6 and 63 then the function should return 2 and 21. Include a
main program that allows the user to enter a numerator and denominator. Then your
program should display the reduced fraction.

Hint: In Exercise 79 you wrote a program for computing the greatest common
divisor of two positive integers. You may find that code useful when complet-
ing this exercise.
"""

# Python function naming guide
# 1) Descriptive and Specific: name should convey what the function does clearly.
# 2) Indicate Action: Start function names with a verb to indicate action or behavior
#       - get
#       - calculate
#       - generate
#       - is (for boolean)
#       - has (for boolean)
#       - ...
# 3) Snake Case: Follow Python's naming conventions for functions: lowercase letters with words separated by underscores
#       - snake_case
# 4) Avoid Single-Letter or Abbreviated Names/parameters:
#       -  Bad: def calc(x, y):
#       -  Better: def calculate_area(length, width):
# 5) Use type hints
#       -  Good: def calculate_area(length: float, width: float) -> float:
#
# Examples: See ex085-095 for some examples
# Shortcut: press CTRL-H (COMMAND-H) for find and replace in vscode


def RENAME_ME(a, b):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> RENAME_ME(6, 63)
    3

    >>> RENAME_ME(100, 1000)
    100

    """
    # TODO: Your code below
    ...


def RENAME_ME(a, b):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> RENAME_ME(6, 63)
    (2, 21)

    >>> RENAME_ME(100, 1000)
    (1, 10)

    >>> RENAME_ME(10, 5)
    (2, 1)

    >>> RENAME_ME(-10, 5)
    (-2, 1)

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 107: Reduce a Fraction to Lowest Terms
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
