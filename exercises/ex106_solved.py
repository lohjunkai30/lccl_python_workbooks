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


def is_leapyear(year):
    if year % 400 == 0:
        return True
    else:
        if year % 100 == 0:
            return False
        else:
            if year % 4 == 0:
                return True
            else:
                return False

def number_of_months(a, b):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> number_of_months(2, 2020)
    29
    >>> number_of_months(2, 2021)
    28
    >>> number_of_months(1, 2021)
    31
    >>> number_of_months(4, 2021)
    30
    >>> number_of_months(7, 2028)
    31
    >>> number_of_months(8, 2027)
    31
    >>> number_of_months(12, 2029)
    31
    >>> number_of_months(10, 2029)
    31
    >>> number_of_months(11, 1784)
    30
    >>> number_of_months(1, 1997)
    31
    >>> number_of_months(3, 1863)
    31
    >>> number_of_months(5, 2000)
    31
    >>> number_of_months(6, 2022)
    30
    >>> number_of_months(9, 2031)
    30
    >>> number_of_months(2, 1500)
    28
    >>> number_of_months(2, 300)
    28
    >>> number_of_months(2, 2022)
    28
    >>> number_of_months(2, 1600)
    29
    >>> number_of_months(2, 2028)
    29

    >>> number_of_months(13, 2021)
    Traceback (most recent call last):
        ...
    ValueError: Month must be between 1 and 12.
    """
    # TODO: Your code below
    days_in_month = {
        1: 31,
        2: 28,
        3: 31,
        4: 30,
        5: 31,
        6: 30,
        7: 31,
        8: 31,
        9: 30,
        10: 31,
        11: 30,
        12: 31,
    }
    if a>12 or a<1:
        raise ValueError(
            "Month must be between 1 and 12."
        )
    if is_leapyear(b):
        days_in_month[2] = 29
    return days_in_month[a]


def main():
    """
    ***************************************************************************
    Exercise 106: Days in a Month
    ***************************************************************************
    Test or demonstrate your code here

    """
    # TODO: Your code below
    
    
    

    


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
