"""
Exercise 19: Free Fall (Solved, 15 Lines)
Create a program that determines how quickly an object is travelling when it hits the
ground. The user will enter the height from which the object is dropped in meters (m).
Because the object is dropped its initial speed is 0m/s. Assume that the acceleration
due to gravity is 9.8m/s².

You can use the formula
    v_f = √(v_i² + 2ad)

to compute the final speed, vf,  when the initial speed, vi, acceleration, a,
and distance, d, are known.
"""

import math


def main():
    r"""
    ***************************************************************************
    Exercise 19: Calculating the final speed of an object in free fall.
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['20.0']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['19.8']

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
