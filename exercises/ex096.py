"""
Exercise 96: Does a String Represent an Integer?

In this exercise you will write a function named isInteger that determines
whether or not the characters in a string represent a valid integer. When deter-
mining if a string represents an integer you should ignore any leading or trailing
white space. Once this white space is ignored, a string represents an integer if its
length is at least one and it only contains digits, or if its first character is either +
or - and the first character is followed by one or more characters, all of which are
digits.

Write a main program that reads a string from the user and reports whether or
not it represents an integer. Ensure that the main program will not run if the file
containing your solution is imported into another program.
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

    >>> RENAME_ME('123')
    True
    >>> RENAME_ME('-123')
    True
    >>> RENAME_ME('+123')
    True
    >>> RENAME_ME('  123  ')
    True


    >>> RENAME_ME('12 3')
    False
    >>> RENAME_ME('12.3')
    False
    >>> RENAME_ME('abc')
    False
    >>> RENAME_ME('  ')
    False
    >>> RENAME_ME('')
    False

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 96: Does a String Represent an Integer?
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
