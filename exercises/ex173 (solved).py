"""
Exercise 173: Total the Values

Write a program that reads values from the user until a blank line is entered. Display
the total of all of the values entered by the user (or 0.0 if the first value entered is
a blank line). Complete this task using recursion. Your program may not use any
loops.

Hint: The body of your recursive function will need to read one value from the
user, and then determine whether or not to make a recursive call. Your function
does not need to take any arguments, but it will need to return a numeric result.
"""


def total(a):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> import unittest.mock as mock
    >>> with mock.patch('builtins.input', side_effect=['5', '3', '']):
    ...     total(input())
    8.0

    >>> with mock.patch('builtins.input', side_effect=['2', '2', '']):
    ...     total(input())
    4.0

    """
    # TODO: Your code below
    if a == "":
        sum1 = 0
        return sum1
    else:
        sum1 = float(a) + total(input())
    return sum1
    


def main():
    r"""
    ***************************************************************************
    Exercise 173: Total the Values
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    num = input()
    print(total(num))


if __name__ == "__main__":
    import doctest

    doctests = doctest.testmod()
    print("=" * 75)
    if doctests.failed == 0:
        print("All tests passed!")
    else:
        print(f"{doctests.failed} test(s) failed!")
    print("=" * 75)

    print("main():")
    main()
