"""
Exercise 106: Days in a Month (47 Lines)

Write a function that determines how many days there are in a particular month. Your
function will take two parameters: The month as an integer between 1 and 12, and
the year as a four digit integer. Ensure that your function reports the correct number
of days in February for leap years. Include a main program that reads a month and
year from the user and displays the number of days in that month. You may find your
solution to Exercise 58 helpful when solving this problem.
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

    >>> RENAME_ME(2, 2020)
    29
    >>> RENAME_ME(2, 2021)
    28
    >>> RENAME_ME(1, 2021)
    31
    >>> RENAME_ME(4, 2021)
    30
    >>> RENAME_ME(7, 2028)
    31
    >>> RENAME_ME(8, 2027)
    31
    >>> RENAME_ME(12, 2029)
    31
    >>> RENAME_ME(10, 2029)
    31
    >>> RENAME_ME(11, 1784)
    30
    >>> RENAME_ME(1, 1997)
    31
    >>> RENAME_ME(3, 1863)
    31
    >>> RENAME_ME(5, 2000)
    31
    >>> RENAME_ME(6, 2022)
    30
    >>> RENAME_ME(9, 2031)
    30
    >>> RENAME_ME(2, 1500)
    28
    >>> RENAME_ME(2, 300)
    28
    >>> RENAME_ME(2, 2022)
    28
    >>> RENAME_ME(2, 1600)
    29
    >>> RENAME_ME(2, 2028)
    29

    >>> RENAME_ME(13, 2021)
    Traceback (most recent call last):
        ...
    ValueError: Month must be between 1 and 12.
    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 106: Days in a Month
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
