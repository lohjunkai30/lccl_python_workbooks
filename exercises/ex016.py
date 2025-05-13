"""
Exercise 16: Area and Volume

Write a program that begins by reading a radius, r, from the user. The program will
continue by computing and displaying the area of a circle with radius r and the
volume of a sphere with radius r. Use the pi constant in the math module in your
calculations.

    Hint: The area of a circle is computed using the formula area =πr^2. The
    volume of a sphere is computed using the formula volume = 4/3 * πr^3
"""

import math
import textwrap


def main():
    r"""
    ***************************************************************************
    Exercise 16: Area of a circle and the volume of a sphere
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['5.0']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> sorted(tests[0])
    ['523.6', '78.5']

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
