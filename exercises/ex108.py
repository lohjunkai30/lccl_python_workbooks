"""
Exercise 108: Reduce Measures (Solved, 87 Lines)

Many recipe books still use cups, tablespoons and teaspoons to describe the volumes
of ingredients used when cooking or baking. While such recipes are easy enough to
follow if you have the appropriate measuring cups and spoons, they can be difficult
to double, triple or quadruple when cooking Christmas dinner for the entire extended
family. For example, a recipe that calls for 4 tablespoons of an ingredient requires 16
tablespoons when quadrupled. However, 16 tablespoons would be better expressed
(and easier to measure) as 1 cup.
Write a function that expresses an imperial volume using the largest units pos-
sible. The function will take the number of units as its first parameter, and the unit
of measure (cup, tablespoon or teaspoon) as its second parameter. It will return a
string representing the measure using the largest possible units as its only result. For
example, if the function is provided with parameters representing 59 teaspoons then
it should return the string “1 cup, 3 tablespoons, 2 teaspoons”.
Hint: One cup is equivalent to 16 tablespoons. One tablespoon is equivalent
to 3 teaspoons.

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

    >>> RENAME_ME(1, 'teaspoon')
    '1 teaspoon'

    >>> RENAME_ME(1, 'tablespoon')
    '1 tablespoon'

    >>> RENAME_ME(1, 'cup')
    '1 cup'

    >>> RENAME_ME(2, 'teaspoon')
    '2 teaspoons'

    >>> RENAME_ME(2, 'tablespoon')
    '2 tablespoons'

    >>> RENAME_ME(2, 'cup')
    '2 cups'

    >>> RENAME_ME(0, 'teaspoon')
    '0 teaspoon'

    >>> RENAME_ME(0, 'tablespoon')
    '0 teaspoon'

    >>> RENAME_ME(0, 'cup')
    '0 teaspoon'

    >>> RENAME_ME(100, 'teaspoon')
    '2 cups, 1 tablespoon, 1 teaspoon'

    >>> RENAME_ME(100, 'tablespoon')
    '6 cups, 4 tablespoons'

    >>> RENAME_ME(100, 'a very big cup')
    Traceback (most recent call last):
        ...
    ValueError: Invalid unit type. Must be 'cup', 'tablespoon', or 'teaspoon'.

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 108: Reduce Measures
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
