"""
Exercise 31: Units of Pressure (20 Lines)

In this exercise you will create a program that reads a pressure from the user in kilopascals.
Once the pressure has been read, your program should report the equivalent
pressure in pounds per square inch (psi), millimeters of mercury (mmHg), and atmospheres (atm).
Use your research skills to determine the conversion factors between these units.
"""

import textwrap


def main():
    r"""
    ***************************************************************************
    Exercise 31: Units of Pressure
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['101.325']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> sorted(tests[0])
    ['1.0', '14.6', '760.0']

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
