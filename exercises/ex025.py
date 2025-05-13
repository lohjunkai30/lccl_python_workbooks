"""
Exercise 25: Units of Time (Again) (Solved, 24 Lines)

In this exercise you will reverse the process described in Exercise 24. Develop a
program that begins by reading a number of seconds from the user. Then your program
should display the equivalent amount of time in the form D:HH:MM:SS, where D,
HH, MM, and SS represent days, hours, minutes, and seconds respectively. The hours,
minutes, and seconds should all be formatted so that they occupy exactly two digits.
Use your research skills to determine what additional character needs to be included in
the format specifier so that leading zeros are used instead of leading spaces when a
number is formatted to a particular width.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 25: Units of Time (Again)
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['93784'] + ['1.0']
    >>> batch_size = 1
    >>> regex = r'\d:\d\d:\d\d:\d\d'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['1:02:03:04']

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
