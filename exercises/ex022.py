"""
Exercise 22: Area of a Triangle (Again) (16 Lines)

In the previous exercise you created a program that computed the area of a triangle
when the length of its base and its height were known. It is also possible to compute
the area of a triangle when the lengths of all three sides are known.
Let s1, s2 and s3 be the lengths of the sides.
Let s =(s1 +s2 +s3)/2.

Then the area of the triangle can be calculated using the following formula:
    area = √(s x(s -s1)x(s -s2)x(s -s3))

Develop a program that reads the lengths of the sides of a triangle from the user
and displays its area.
"""

import math


def main():
    r"""
    ***************************************************************************
    Exercise 22: Area of a Triangle (Heron's Formula)
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['3.0', '4.0', '5.0']
    >>> batch_size = 3
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['6.0']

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
