"""
Exercise 109: Magic Dates (Solved, 26 Lines)

A magic date is a date where the day multiplied by the month is equal to the two digit
year. For example, June 10, 1960 is a magic date because June is the sixth month, and
6 times 10 is 60, which is equal to the two digit year. Write a function that determines
whether or not a date is a magic date. Use your function to create a main program
that finds and displays all of the magic dates in the 20th century. You will probably
find your solution to Exercise 106 helpful when completing this exercise.

Updates performed on individual list elements (where the name of the list, fol-
lowed by an index enclosed in square brackets, appears on the left side of an assign-
ment operator) also modify both the parameter variable and the argument that was
provided when the function was called. However, assignments to the entire list (where
only the name of the list appears to the left of the assignment operator) only impact
the parameter variable. Such assignments do not impact the argument provided when
the function was called.

The differences in behavior between list parameters and parameters of other
types may seem arbitrary, as might the choice to have some changes apply to both
the parameter variable and the argument while others only change the parameter
variable. However, this is not the case. There are important technical reasons for
these differences, but those details are beyond the scope of a brief introduction to
Python
"""

from ex106 import get_days_in_month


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


def RENAME_ME(a, b, c):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> RENAME_ME(10, 6, 1960)
    True
    >>> RENAME_ME(11, 6, 1960)
    False

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 109: Magic Dates
    ***************************************************************************

    >>> main() # doctest: +ELLIPSIS, +NORMALIZE_WHITESPACE
    Magic dates in the 20th century:
    ...
    1/2/1902 is a magic date
    3/1/1903 is a magic date
    1/3/1903 is a magic date
    ...
    14/7/1998 is a magic date
    11/9/1999 is a magic date
    9/11/1999 is a magic date

    """
    # TODO: Your code below
    ...


if __name__ == "__main__":
    import doctest

    result = doctest.testmod()
    print("=" * 75)
    if result.failed == 0:
        print("All tests passed!")
    else:
        print(f"{result.failed} tests failed!")
    print("=" * 75)

    main()
