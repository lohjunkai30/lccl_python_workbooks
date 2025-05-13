"""
Exercise 97: Operator Precedence

Write a function named precedence that returns an integer representing the prece-
dence of a mathematical operator. A string containing the operator will be passed to
the function as its only parameter. Your function should return 1 for + and -, 2 for *
and /, and 3 for ˆ. If the string passed to the function is not one of these operators
then the function should return -1. Include a main program that reads an operator
from the user and either displays the operator’s precedence or an error message indi-
cating that the input was not an operator. Your main program should only run when
the file containing your solution has not been imported into another program.

In this exercise, along with others that appear later in the book, we will use
ˆ to represent exponentiation. Using ˆ instead of Python’s choice of **
will make these exercises easier because an operator will always be a single
character.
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


def RENAME_ME(a):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> RENAME_ME('+')
    1
    >>> RENAME_ME('-')
    1
    >>> RENAME_ME('*')
    2
    >>> RENAME_ME('/')
    2
    >>> RENAME_ME('^')
    3
    >>> RENAME_ME('%')
    -1
    >>> RENAME_ME('a')
    -1

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 97: Operator Precedence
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
