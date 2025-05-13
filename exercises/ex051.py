"""
Exercise 51: Roots of a Quadratic Function

This program computes the real roots of a quadratic function `f(x) = ax^2 + bx + c`.
It uses the quadratic formula:

    root = (-b ± √(b² - 4ac)) / 2a

The discriminant (b² - 4ac) determines the number of real roots:
- If the discriminant is negative, there are no real roots.
- If the discriminant is 0, there is one real root.
- If the discriminant is positive, there are two real roots.

The program prompts the user for values of a, b, and c, and displays the roots.
"""

import math


def main():
    r"""
    ***************************************************************************
    Exercise 51: Roots of a Quadratic Function
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1', '-3', '2', '1', '2', '1', '1', '0', '1']
    >>> batch_size = 3
    >>> regex = f'two|no|one|{REGEX_FLOAT_1DP}'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['two', '2.0', '1.0']

    >>> tests[1]
    ['one', '-1.0']

    >>> tests[2]
    ['no']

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
