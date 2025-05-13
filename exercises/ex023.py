"""
Exercise 23: Area of a Regular Polygon (Solved, 14 Lines)

A polygon is regular if its sides are all the same length and the angles between all of
the adjacent sides are equal. The area of a regular polygon can be computed using
the following formula, where s is the length of a side and n is the number of sides:

area = n × s^2 / (4 × tan(π / n))

Write a program that reads s and n from the user and then displays the area of a
regular polygon constructed from these values.
"""

import math


def main():
    r"""
    ***************************************************************************
    Exercise 23: Area of a Regular Polygon
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['5', '3.0'] + ['1.0', '2.0']
    >>> batch_size = 2
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['15.4']

    >>> tests[1]
    ["valueerror: invalid literal for int() with base 10: '1.0'"]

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
        print(f"{doctests.failed} test(s) failed!")
    print("=" * 75)

    print("main():")
    main()
