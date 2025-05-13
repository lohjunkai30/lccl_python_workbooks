"""
Exercise 15: Distance Units

In this exercise, you will create a program that begins by reading a measurement
in feet from the user. Then your program should display the equivalent distance in
inches, yards and miles. Use the Internet to look up the necessary conversion factors
if you don't have them memorized

"""

import textwrap


def main():
    r"""
    ***************************************************************************
    Exercise 15: Distance Units
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1234.5']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> sorted(tests[0])
    ['0.2', '14814.0', '411.5']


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
